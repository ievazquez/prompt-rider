"""File management for saving and loading prompts."""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from .config import settings, Domain


class FileManager:
    """Manages saving and loading of optimized prompts."""

    def __init__(self, base_dir: Optional[Path] = None):
        """
        Initialize the file manager.

        Args:
            base_dir: Base directory for saved prompts (defaults to settings)
        """
        self.base_dir = Path(base_dir) if base_dir else settings.saved_prompts_dir
        self._ensure_directories()

    def _ensure_directories(self):
        """Ensure the base directory and subdirectories exist."""
        self.base_dir.mkdir(parents=True, exist_ok=True)

        # Create subdirectories for each domain
        for domain in Domain.ALL:
            (self.base_dir / domain).mkdir(exist_ok=True)

    def save_prompt(
        self,
        optimized_prompt: str,
        original_input: str,
        domain: str,
        metadata: Optional[Dict] = None,
        filename: Optional[str] = None,
        format: str = "md"
    ) -> Path:
        """
        Save an optimized prompt to a file.

        Args:
            optimized_prompt: The optimized prompt text
            original_input: The original user input
            domain: The domain category
            metadata: Additional metadata to save
            filename: Custom filename (auto-generated if not provided)
            format: File format ('md' or 'txt' or 'json')

        Returns:
            Path to the saved file
        """
        # Generate filename if not provided
        if not filename:
            filename = self._generate_filename(original_input, domain)

        # Ensure the filename has the correct extension
        if not filename.endswith(f".{format}"):
            filename = f"{filename}.{format}"

        # Create the full path
        file_path = self.base_dir / domain / filename

        # Prepare metadata
        full_metadata = {
            "timestamp": datetime.now().isoformat(),
            "domain": domain,
            "original_input": original_input,
            **(metadata or {})
        }

        # Save based on format
        if format == "json":
            self._save_json(file_path, optimized_prompt, full_metadata)
        elif format == "md":
            self._save_markdown(file_path, optimized_prompt, full_metadata)
        else:  # txt
            self._save_text(file_path, optimized_prompt, full_metadata)

        return file_path

    def _generate_filename(self, original_input: str, domain: str) -> str:
        """
        Generate a human-readable filename from the input.

        Args:
            original_input: The original user input
            domain: The domain category

        Returns:
            Generated filename (without extension)
        """
        # Take first few words of input for filename
        words = original_input.split()[:6]
        base_name = "_".join(words)

        # Clean up the filename
        base_name = "".join(c if c.isalnum() or c in "-_ " else "_" for c in base_name)
        base_name = base_name.replace(" ", "_").lower()

        # Limit length
        if len(base_name) > 50:
            base_name = base_name[:50]

        # Add timestamp to ensure uniqueness
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        return f"{base_name}_{timestamp}"

    def _save_markdown(self, file_path: Path, prompt: str, metadata: Dict):
        """Save prompt in Markdown format with metadata."""
        content = f"""# Optimized Prompt

**Domain:** {Domain.get_display_name(metadata['domain'])}
**Created:** {metadata['timestamp']}

## Original Input

```
{metadata['original_input']}
```

## Optimized Prompt

{prompt}

---

## Metadata

"""
        # Add other metadata
        for key, value in metadata.items():
            if key not in ['domain', 'timestamp', 'original_input']:
                content += f"- **{key.replace('_', ' ').title()}:** {value}\n"

        file_path.write_text(content, encoding='utf-8')

    def _save_text(self, file_path: Path, prompt: str, metadata: Dict):
        """Save prompt in plain text format with metadata header."""
        content = f"""OPTIMIZED PROMPT
{'=' * 70}

Domain: {Domain.get_display_name(metadata['domain'])}
Created: {metadata['timestamp']}

Original Input:
{metadata['original_input']}

{'=' * 70}

{prompt}

{'=' * 70}
"""
        file_path.write_text(content, encoding='utf-8')

    def _save_json(self, file_path: Path, prompt: str, metadata: Dict):
        """Save prompt in JSON format."""
        data = {
            "optimized_prompt": prompt,
            "metadata": metadata
        }

        file_path.write_text(
            json.dumps(data, indent=2, ensure_ascii=False),
            encoding='utf-8'
        )

    def load_prompt(self, file_path: Path) -> Dict:
        """
        Load a saved prompt from a file.

        Args:
            file_path: Path to the saved prompt file

        Returns:
            Dictionary with prompt and metadata
        """
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if file_path.suffix == ".json":
            return json.loads(file_path.read_text(encoding='utf-8'))
        else:
            # For md/txt files, just return the content
            return {
                "optimized_prompt": file_path.read_text(encoding='utf-8'),
                "metadata": {"file_path": str(file_path)}
            }

    def list_saved_prompts(
        self,
        domain: Optional[str] = None,
        limit: Optional[int] = None
    ) -> List[Dict]:
        """
        List saved prompts, optionally filtered by domain.

        Args:
            domain: Filter by domain (None for all domains)
            limit: Maximum number of prompts to return

        Returns:
            List of dictionaries with file info
        """
        prompts = []

        # Determine which directories to search
        if domain and domain in Domain.ALL:
            search_dirs = [self.base_dir / domain]
        else:
            search_dirs = [self.base_dir / d for d in Domain.ALL]

        # Collect all prompt files
        for search_dir in search_dirs:
            if not search_dir.exists():
                continue

            for file_path in search_dir.glob("*"):
                if file_path.is_file() and file_path.suffix in ['.md', '.txt', '.json']:
                    stat = file_path.stat()
                    prompts.append({
                        "path": file_path,
                        "name": file_path.name,
                        "domain": file_path.parent.name,
                        "size": stat.st_size,
                        "modified": datetime.fromtimestamp(stat.st_mtime),
                        "created": datetime.fromtimestamp(stat.st_ctime)
                    })

        # Sort by creation time (newest first)
        prompts.sort(key=lambda x: x['created'], reverse=True)

        # Apply limit if specified
        if limit:
            prompts = prompts[:limit]

        return prompts

    def delete_prompt(self, file_path: Path) -> bool:
        """
        Delete a saved prompt file.

        Args:
            file_path: Path to the file to delete

        Returns:
            True if deleted successfully
        """
        file_path = Path(file_path)

        if file_path.exists():
            file_path.unlink()
            return True

        return False

    def get_statistics(self) -> Dict:
        """
        Get statistics about saved prompts.

        Returns:
            Dictionary with statistics
        """
        stats = {
            "total_prompts": 0,
            "by_domain": {},
            "total_size_bytes": 0
        }

        for domain in Domain.ALL:
            domain_dir = self.base_dir / domain
            if domain_dir.exists():
                files = list(domain_dir.glob("*"))
                count = len([f for f in files if f.is_file()])
                size = sum(f.stat().st_size for f in files if f.is_file())

                stats["by_domain"][domain] = {
                    "count": count,
                    "size_bytes": size
                }
                stats["total_prompts"] += count
                stats["total_size_bytes"] += size

        return stats
