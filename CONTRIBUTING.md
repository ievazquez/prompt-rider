# Contributing to Prompt Rider

Thank you for your interest in contributing to Prompt Rider! This document provides guidelines and instructions for contributing.

## Development Setup

### 1. Clone and Install

```bash
git clone https://github.com/yourusername/prompt-rider.git
cd prompt-rider
pip install -e ".[dev]"
```

### 2. Set Up Environment

```bash
cp .env.example .env
# Add your API keys to .env
```

### 3. Install Development Dependencies

```bash
pip install -r requirements.txt
```

## Project Structure

```
prompt-rider/
├── prompt_rider/          # Main package
│   ├── __init__.py       # Package initialization
│   ├── cli.py            # CLI interface (Click)
│   ├── analyzer.py       # Intent/domain detection
│   ├── optimizer.py      # LLM-based optimization
│   ├── interactive.py    # Interactive mode
│   ├── file_manager.py   # File operations
│   └── config.py         # Configuration
├── examples/             # Usage examples
├── saved_prompts/        # Default save directory
├── tests/               # Test suite (to be added)
├── README.md            # Main documentation
├── QUICKSTART.md        # Quick start guide
├── requirements.txt     # Dependencies
└── setup.py            # Package setup
```

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. If not, create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs. actual behavior
   - Your environment (OS, Python version, etc.)
   - Error messages or logs

### Suggesting Features

1. Check existing issues for similar suggestions
2. Create a new issue with:
   - Clear description of the feature
   - Use cases and benefits
   - Possible implementation approach (optional)

### Code Contributions

#### 1. Find or Create an Issue

- Look for issues labeled `good first issue` or `help wanted`
- Or create a new issue for your proposed change
- Discuss your approach before starting

#### 2. Fork and Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

#### 3. Make Your Changes

- Follow the existing code style
- Add docstrings to new functions/classes
- Update documentation if needed
- Add examples if appropriate

#### 4. Test Your Changes

```bash
# Manual testing
prompt-rider optimize "test input" --interactive

# Run tests (when available)
pytest
```

#### 5. Commit and Push

```bash
git add .
git commit -m "Clear description of changes"
git push origin feature/your-feature-name
```

#### 6. Create Pull Request

- Provide a clear title and description
- Reference related issues
- Describe what you changed and why
- Include screenshots for UI changes

## Code Style Guidelines

### Python Code Style

- Follow PEP 8
- Use type hints where appropriate
- Keep functions focused and single-purpose
- Maximum line length: 100 characters

### Example

```python
def optimize_prompt(
    user_input: str,
    domain: str,
    context: Optional[Dict] = None
) -> Dict:
    """
    Optimize a user prompt for LLM usage.

    Args:
        user_input: The user's rough prompt
        domain: Target domain (programming, data_analysis, general)
        context: Additional context from interactive mode

    Returns:
        Dictionary with optimized prompt and metadata
    """
    # Implementation
    pass
```

### Documentation

- Use clear, concise language
- Include examples where helpful
- Keep README.md up to date
- Document all CLI options

### Commit Messages

Format:
```
<type>: <short summary>

<detailed description if needed>

Fixes #<issue-number>
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (no logic change)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Examples:
```
feat: Add support for custom templates

Added ability to use custom prompt templates for optimization.
Users can now specify template files via --template flag.

Fixes #42
```

## Areas for Contribution

### High Priority

1. **Test Suite**: Add unit and integration tests
2. **Documentation**: Improve and expand documentation
3. **Error Handling**: Enhance error messages and recovery
4. **Templates**: Add more domain-specific templates
5. **Examples**: Create more usage examples

### Feature Ideas

1. **Template System**: Custom prompt templates
2. **Prompt History**: Track and manage prompt history
3. **Batch Processing**: Optimize multiple prompts at once
4. **Export Formats**: Additional export formats (PDF, HTML)
5. **Prompt Versioning**: Track prompt iterations
6. **Team Sharing**: Share prompts across teams
7. **Prompt Analytics**: Track which prompts work best
8. **GUI Interface**: Web or desktop interface
9. **IDE Integration**: VS Code extension
10. **More LLM Providers**: Support for additional LLM APIs

### Code Quality

1. Add type hints throughout
2. Improve error handling
3. Add logging
4. Performance optimization
5. Code coverage improvements

## Testing

### Manual Testing Checklist

Before submitting a PR, test:

- [ ] Interactive mode works correctly
- [ ] Direct mode works correctly
- [ ] Domain detection is accurate
- [ ] File saving works in all formats (md, txt, json)
- [ ] List command shows saved prompts
- [ ] Config command displays settings
- [ ] Error messages are clear and helpful
- [ ] Works on your target OS

### Unit Tests (To be implemented)

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=prompt_rider
```

## Development Tips

### Testing CLI Commands

```bash
# Test direct invocation
python -m prompt_rider.cli optimize "test input"

# Test installed command
prompt-rider optimize "test input"

# Debug mode (shows full tracebacks)
prompt-rider optimize "test" --debug
```

### Working with API Keys

- Never commit API keys to the repository
- Use `.env` file for local development
- Keys in `.env` are automatically ignored by git

### Adding New Features

1. Start with the interface (CLI arguments)
2. Implement core logic in appropriate module
3. Add integration in cli.py
4. Update documentation
5. Add examples

## Questions or Need Help?

- Open an issue with your question
- Join discussions in existing issues
- Reach out to maintainers

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help others learn and grow

## License

By contributing to Prompt Rider, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Prompt Rider! 🚀
