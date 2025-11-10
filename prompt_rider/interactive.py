"""Interactive mode for guided prompt creation."""

from typing import Dict, List, Optional
from rich.console import Console
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich.table import Table
from .config import Domain
from .analyzer import PromptAnalyzer


console = Console()


class InteractiveMode:
    """Handles interactive prompt creation with step-by-step guidance."""

    def __init__(self, analyzer: Optional[PromptAnalyzer] = None):
        """
        Initialize interactive mode.

        Args:
            analyzer: PromptAnalyzer instance (created if not provided)
        """
        self.analyzer = analyzer or PromptAnalyzer()

    def run(self, initial_input: Optional[str] = None) -> Dict:
        """
        Run the interactive mode to gather prompt information.

        Args:
            initial_input: Optional initial input from user

        Returns:
            Dictionary with gathered context and domain information
        """
        console.print("\n[bold cyan]Welcome to Prompt Rider Interactive Mode![/bold cyan]")
        console.print("Let's create an optimized prompt together.\n")

        # Get initial input if not provided
        if not initial_input:
            initial_input = Prompt.ask(
                "[bold]What would you like to create a prompt for?[/bold]"
            )

        # Analyze the input
        analysis = self.analyzer.analyze(initial_input)

        # Show analysis
        self._show_analysis(analysis)

        # Confirm or change domain
        domain = self._confirm_domain(analysis["domain"])

        # Gather domain-specific context
        context = self._gather_context(domain, initial_input, analysis)

        return {
            "initial_input": initial_input,
            "domain": domain,
            "context": context,
            "analysis": analysis
        }

    def _show_analysis(self, analysis: Dict):
        """Display the analysis results to the user."""
        table = Table(title="Prompt Analysis", show_header=True, header_style="bold magenta")
        table.add_column("Aspect", style="cyan")
        table.add_column("Value", style="green")

        table.add_row(
            "Domain",
            f"{Domain.get_display_name(analysis['domain'])} ({analysis['domain_confidence']:.0%} confidence)"
        )
        table.add_row(
            "Intent",
            f"{analysis['intent'].replace('_', ' ').title()} ({analysis['intent_confidence']:.0%} confidence)"
        )

        if analysis['keywords']:
            table.add_row(
                "Key Concepts",
                ", ".join(analysis['keywords'][:5])
            )

        console.print("\n")
        console.print(table)
        console.print("\n")

    def _confirm_domain(self, detected_domain: str) -> str:
        """
        Confirm the detected domain with the user.

        Args:
            detected_domain: The automatically detected domain

        Returns:
            Confirmed domain
        """
        domain_name = Domain.get_display_name(detected_domain)

        if Confirm.ask(f"Is this a [bold]{domain_name}[/bold] prompt?", default=True):
            return detected_domain

        # Let user choose domain
        console.print("\nPlease select the correct domain:")
        for i, domain in enumerate(Domain.ALL, 1):
            console.print(f"  {i}. {Domain.get_display_name(domain)}")

        choice = Prompt.ask(
            "Enter your choice",
            choices=[str(i) for i in range(1, len(Domain.ALL) + 1)],
            default="1"
        )

        return Domain.ALL[int(choice) - 1]

    def _gather_context(self, domain: str, initial_input: str, analysis: Dict) -> Dict:
        """
        Gather domain-specific context through questions.

        Args:
            domain: The selected domain
            initial_input: The initial user input
            analysis: Analysis results

        Returns:
            Dictionary with gathered context
        """
        console.print(f"\n[bold]Gathering context for {Domain.get_display_name(domain)}...[/bold]\n")

        if domain == Domain.PROGRAMMING:
            return self._gather_programming_context(initial_input, analysis)
        elif domain == Domain.DATA_ANALYSIS:
            return self._gather_data_analysis_context(initial_input, analysis)
        else:
            return self._gather_general_context(initial_input, analysis)

    def _gather_programming_context(self, initial_input: str, analysis: Dict) -> Dict:
        """Gather programming-specific context."""
        context = {}

        # Programming language
        context["language"] = Prompt.ask(
            "What programming language(s)?",
            default="Python"
        )

        # Frameworks/libraries
        if Confirm.ask("Are you using any specific frameworks or libraries?", default=False):
            context["frameworks"] = Prompt.ask("Which ones?")

        # Environment/platform
        context["environment"] = Prompt.ask(
            "Target environment/platform?",
            default="General"
        )

        # Code quality preferences
        if Confirm.ask("Any specific code quality requirements?", default=False):
            context["quality_requirements"] = Prompt.ask(
                "Please specify (e.g., include tests, add comments, follow PEP8)"
            )

        # Input/output format
        if "code" in initial_input.lower() or analysis["intent"] == "code_generation":
            if Confirm.ask("Should the code include input/output examples?", default=True):
                context["include_examples"] = "yes"

        # Additional constraints
        context["additional_notes"] = Prompt.ask(
            "Any additional requirements or constraints?",
            default="None"
        )

        return context

    def _gather_data_analysis_context(self, initial_input: str, analysis: Dict) -> Dict:
        """Gather data analysis-specific context."""
        context = {}

        # Data format
        context["data_format"] = Prompt.ask(
            "What format is your data in?",
            default="CSV"
        )

        # Analysis objective
        context["objective"] = Prompt.ask(
            "What's the main objective of your analysis?"
        )

        # Tools/libraries
        if Confirm.ask("Are you using specific tools/libraries (e.g., pandas, SQL)?", default=False):
            context["tools"] = Prompt.ask("Which ones?")

        # Visualization needs
        if Confirm.ask("Do you need visualizations?", default=False):
            context["visualization"] = Prompt.ask(
                "What type? (e.g., charts, dashboards, plots)"
            )

        # Target audience
        context["audience"] = Prompt.ask(
            "Who is the target audience?",
            default="Technical team"
        )

        # Metrics/KPIs
        if Confirm.ask("Are there specific metrics or KPIs to track?", default=False):
            context["metrics"] = Prompt.ask("Which ones?")

        # Additional context
        context["additional_notes"] = Prompt.ask(
            "Any additional context or requirements?",
            default="None"
        )

        return context

    def _gather_general_context(self, initial_input: str, analysis: Dict) -> Dict:
        """Gather general context for non-specific domains."""
        context = {}

        # Desired output format
        context["output_format"] = Prompt.ask(
            "What format would you like the output in?",
            default="Detailed explanation"
        )

        # Target audience
        context["audience"] = Prompt.ask(
            "Who is the target audience?",
            default="General"
        )

        # Tone/style
        context["tone"] = Prompt.ask(
            "Preferred tone/style?",
            default="Professional"
        )

        # Additional context
        context["additional_notes"] = Prompt.ask(
            "Any additional context or requirements?",
            default="None"
        )

        return context

    def show_result(self, optimized_prompt: str, original_input: str):
        """
        Display the optimized prompt to the user.

        Args:
            optimized_prompt: The optimized prompt
            original_input: The original user input
        """
        console.print("\n" + "=" * 70 + "\n")

        # Show original
        console.print(Panel(
            original_input,
            title="[bold]Original Input[/bold]",
            border_style="yellow"
        ))

        console.print("\n")

        # Show optimized
        console.print(Panel(
            optimized_prompt,
            title="[bold cyan]Optimized Prompt[/bold cyan]",
            border_style="green"
        ))

        console.print("\n" + "=" * 70 + "\n")

    def ask_for_feedback(self) -> Optional[str]:
        """
        Ask user if they want to provide feedback for re-optimization.

        Returns:
            Feedback string or None if user is satisfied
        """
        if Confirm.ask("\nAre you satisfied with this optimized prompt?", default=True):
            return None

        feedback = Prompt.ask(
            "What would you like to improve?"
        )

        return feedback

    def ask_to_save(self) -> bool:
        """
        Ask user if they want to save the prompt.

        Returns:
            True if user wants to save
        """
        return Confirm.ask("\nWould you like to save this optimized prompt?", default=True)

    def get_save_preferences(self) -> Dict:
        """
        Get user preferences for saving the prompt.

        Returns:
            Dictionary with save preferences
        """
        preferences = {}

        # File format
        format_choice = Prompt.ask(
            "File format?",
            choices=["md", "txt", "json"],
            default="md"
        )
        preferences["format"] = format_choice

        # Custom filename
        if Confirm.ask("Use a custom filename?", default=False):
            preferences["filename"] = Prompt.ask("Enter filename (without extension)")
        else:
            preferences["filename"] = None

        return preferences
