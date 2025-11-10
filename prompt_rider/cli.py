"""Main CLI interface for Prompt Rider."""

import sys
from pathlib import Path
from typing import Optional
import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import print as rprint

from .analyzer import PromptAnalyzer
from .optimizer import PromptOptimizer
from .file_manager import FileManager
from .interactive import InteractiveMode
from .config import Domain, settings

console = Console()


@click.group(invoke_without_command=True)
@click.option('--version', is_flag=True, help='Show version information')
@click.pass_context
def cli(ctx, version):
    """
    Prompt Rider - Transform rough prompt ideas into optimized LLM prompts.

    A CLI tool that helps you create high-quality prompts for ChatGPT, Claude,
    and other Large Language Models. Specializes in programming and data analysis domains.
    """
    if version:
        from . import __version__
        console.print(f"Prompt Rider version {__version__}")
        return

    if ctx.invoked_subcommand is None:
        # No subcommand provided, show help
        console.print(ctx.get_help())


@cli.command()
@click.argument('prompt', required=False)
@click.option('-d', '--domain', type=click.Choice(['programming', 'data_analysis', 'general']),
              help='Specify the domain explicitly')
@click.option('-i', '--interactive', is_flag=True, help='Use interactive mode')
@click.option('-o', '--output', type=click.Path(), help='Save to specific file path')
@click.option('-f', '--format', type=click.Choice(['md', 'txt', 'json']), default='md',
              help='Output file format (default: md)')
@click.option('--no-save', is_flag=True, help='Do not save the optimized prompt')
@click.option('--provider', type=click.Choice(['anthropic', 'openai']),
              help='LLM provider to use')
@click.option('--api-key', help='API key for the LLM provider')
def optimize(prompt, domain, interactive, output, format, no_save, provider, api_key):
    """
    Optimize a prompt for use with LLMs.

    Examples:

        # Interactive mode (recommended for first-time users)
        prompt-rider optimize --interactive

        # Quick optimization with direct input
        prompt-rider optimize "write a function to sort a list"

        # Specify domain explicitly
        prompt-rider optimize "analyze sales data" --domain data_analysis

        # Save to specific location
        prompt-rider optimize "debug my code" --output my_prompt.md
    """
    try:
        # Check for API key
        _check_api_configuration(provider)

        # Initialize components
        analyzer = PromptAnalyzer()
        optimizer = PromptOptimizer(provider=provider, api_key=api_key)
        file_manager = FileManager()
        interactive_mode = InteractiveMode(analyzer)

        # Get prompt input
        if interactive or not prompt:
            # Run interactive mode
            result = interactive_mode.run(initial_input=prompt)
            user_input = result["initial_input"]
            domain = result["domain"]
            context = result["context"]
            analysis = result["analysis"]
        else:
            # Direct mode
            user_input = prompt
            context = None

            # Analyze if domain not specified
            if not domain:
                console.print("\n[cyan]Analyzing your prompt...[/cyan]")
                analysis = analyzer.analyze(user_input)
                domain = analysis["domain"]

                # Show brief analysis
                console.print(f"Detected domain: [bold]{Domain.get_display_name(domain)}[/bold]\n")
            else:
                analysis = None

        # Optimize the prompt
        console.print("[cyan]Optimizing your prompt...[/cyan]")

        with console.status("[bold green]Processing with AI..."):
            optimization_result = optimizer.optimize(
                user_input=user_input,
                domain=domain,
                intent=analysis.get("intent") if analysis else None,
                context=context
            )

        optimized_prompt = optimization_result["optimized_prompt"]

        # Display result
        if interactive:
            interactive_mode.show_result(optimized_prompt, user_input)
        else:
            _display_result(optimized_prompt, user_input)

        # Handle feedback loop in interactive mode
        if interactive:
            feedback = interactive_mode.ask_for_feedback()

            while feedback:
                console.print("\n[cyan]Re-optimizing based on your feedback...[/cyan]")

                with console.status("[bold green]Processing with AI..."):
                    optimization_result = optimizer.optimize_with_feedback(
                        user_input=user_input,
                        domain=domain,
                        feedback=feedback,
                        previous_optimization=optimized_prompt
                    )

                optimized_prompt = optimization_result["optimized_prompt"]
                interactive_mode.show_result(optimized_prompt, user_input)

                feedback = interactive_mode.ask_for_feedback()

        # Save the prompt
        if not no_save:
            should_save = interactive_mode.ask_to_save() if interactive else True

            if should_save:
                save_prefs = interactive_mode.get_save_preferences() if interactive else {
                    "format": format,
                    "filename": None
                }

                # Use custom output path if provided
                if output:
                    output_path = Path(output)
                    output_path.parent.mkdir(parents=True, exist_ok=True)
                    output_path.write_text(optimized_prompt, encoding='utf-8')
                    saved_path = output_path
                else:
                    saved_path = file_manager.save_prompt(
                        optimized_prompt=optimized_prompt,
                        original_input=user_input,
                        domain=domain,
                        metadata=optimization_result,
                        filename=save_prefs.get("filename"),
                        format=save_prefs.get("format", format)
                    )

                console.print(f"\n[green]Prompt saved to:[/green] {saved_path}")

        console.print("\n[bold green]Done! Your optimized prompt is ready to use.[/bold green]")

    except ValueError as e:
        console.print(f"\n[red]Error:[/red] {str(e)}", style="bold red")
        sys.exit(1)
    except RuntimeError as e:
        console.print(f"\n[red]Runtime Error:[/red] {str(e)}", style="bold red")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[red]Unexpected Error:[/red] {str(e)}", style="bold red")
        if "--debug" in sys.argv:
            raise
        sys.exit(1)


@cli.command()
@click.option('-d', '--domain', type=click.Choice(['programming', 'data_analysis', 'general']),
              help='Filter by domain')
@click.option('-l', '--limit', type=int, default=10, help='Number of prompts to show')
def list(domain, limit):
    """List saved prompts."""
    file_manager = FileManager()
    prompts = file_manager.list_saved_prompts(domain=domain, limit=limit)

    if not prompts:
        console.print("\n[yellow]No saved prompts found.[/yellow]")
        return

    table = Table(title=f"Saved Prompts ({len(prompts)})", show_header=True, header_style="bold magenta")
    table.add_column("Name", style="cyan", no_wrap=False)
    table.add_column("Domain", style="green")
    table.add_column("Created", style="yellow")
    table.add_column("Size", style="blue")

    for prompt in prompts:
        table.add_row(
            prompt["name"],
            Domain.get_display_name(prompt["domain"]),
            prompt["created"].strftime("%Y-%m-%d %H:%M"),
            f"{prompt['size']:,} bytes"
        )

    console.print("\n")
    console.print(table)
    console.print("\n")


@cli.command()
@click.argument('file_path', type=click.Path(exists=True))
def show(file_path):
    """Display a saved prompt."""
    file_manager = FileManager()

    try:
        result = file_manager.load_prompt(Path(file_path))
        console.print("\n")
        console.print(Panel(
            result["optimized_prompt"],
            title=f"[bold]{Path(file_path).name}[/bold]",
            border_style="cyan"
        ))
        console.print("\n")
    except Exception as e:
        console.print(f"\n[red]Error loading prompt:[/red] {str(e)}")
        sys.exit(1)


@cli.command()
def stats():
    """Show statistics about saved prompts."""
    file_manager = FileManager()
    statistics = file_manager.get_statistics()

    console.print("\n[bold cyan]Prompt Rider Statistics[/bold cyan]\n")

    # Overall stats
    console.print(f"Total Prompts: [bold]{statistics['total_prompts']}[/bold]")
    console.print(f"Total Size: [bold]{statistics['total_size_bytes']:,} bytes[/bold]\n")

    # By domain
    if statistics['by_domain']:
        table = Table(title="By Domain", show_header=True, header_style="bold magenta")
        table.add_column("Domain", style="cyan")
        table.add_column("Count", style="green")
        table.add_column("Size", style="yellow")

        for domain, stats in statistics['by_domain'].items():
            if stats['count'] > 0:
                table.add_row(
                    Domain.get_display_name(domain),
                    str(stats['count']),
                    f"{stats['size_bytes']:,} bytes"
                )

        console.print(table)
        console.print("\n")


@cli.command()
@click.argument('file_path', type=click.Path(exists=True))
@click.option('--confirm', is_flag=True, help='Skip confirmation prompt')
def delete(file_path, confirm):
    """Delete a saved prompt."""
    from rich.prompt import Confirm

    file_manager = FileManager()
    path = Path(file_path)

    if not confirm:
        if not Confirm.ask(f"Delete [red]{path.name}[/red]?"):
            console.print("Cancelled.")
            return

    if file_manager.delete_prompt(path):
        console.print(f"\n[green]Deleted:[/green] {path.name}\n")
    else:
        console.print(f"\n[red]Error:[/red] Could not delete {path.name}\n")
        sys.exit(1)


@cli.command()
def config():
    """Show current configuration."""
    console.print("\n[bold cyan]Prompt Rider Configuration[/bold cyan]\n")

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Setting", style="cyan")
    table.add_column("Value", style="green")

    # API configuration
    table.add_row(
        "Default Provider",
        settings.default_provider
    )

    table.add_row(
        "Anthropic API Key",
        "✓ Set" if settings.anthropic_api_key else "✗ Not set"
    )

    table.add_row(
        "OpenAI API Key",
        "✓ Set" if settings.openai_api_key else "✗ Not set"
    )

    table.add_row(
        "Anthropic Model",
        settings.anthropic_model
    )

    table.add_row(
        "Saved Prompts Directory",
        str(settings.saved_prompts_dir)
    )

    console.print(table)
    console.print("\n")


def _check_api_configuration(provider: Optional[str] = None):
    """Check if API is configured properly."""
    provider = provider or settings.default_provider

    if provider == "anthropic":
        if not settings.anthropic_api_key:
            console.print("\n[red]Error:[/red] Anthropic API key not configured.")
            console.print("\nPlease set the ANTHROPIC_API_KEY environment variable:")
            console.print("  [cyan]export ANTHROPIC_API_KEY='your-api-key'[/cyan]")
            console.print("\nOr create a .env file in the current directory with:")
            console.print("  [cyan]ANTHROPIC_API_KEY=your-api-key[/cyan]\n")
            sys.exit(1)
    elif provider == "openai":
        if not settings.openai_api_key:
            console.print("\n[red]Error:[/red] OpenAI API key not configured.")
            console.print("\nPlease set the OPENAI_API_KEY environment variable:")
            console.print("  [cyan]export OPENAI_API_KEY='your-api-key'[/cyan]\n")
            sys.exit(1)


def _display_result(optimized_prompt: str, original_input: str):
    """Display optimization result in non-interactive mode."""
    console.print("\n" + "=" * 70 + "\n")

    console.print(Panel(
        original_input,
        title="[bold]Original Input[/bold]",
        border_style="yellow"
    ))

    console.print("\n")

    console.print(Panel(
        optimized_prompt,
        title="[bold cyan]Optimized Prompt[/bold cyan]",
        border_style="green"
    ))

    console.print("\n" + "=" * 70 + "\n")


def main():
    """Entry point for the CLI."""
    cli()


if __name__ == "__main__":
    main()
