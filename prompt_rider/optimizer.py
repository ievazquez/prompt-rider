"""Core prompt optimization using LLM APIs."""

import os
from typing import Dict, Optional
from anthropic import Anthropic
from .config import settings, Domain


class PromptOptimizer:
    """Optimizes user prompts using LLM APIs."""

    def __init__(self, provider: Optional[str] = None, api_key: Optional[str] = None):
        """
        Initialize the optimizer with specified provider.

        Args:
            provider: LLM provider ('anthropic' or 'openai')
            api_key: API key for the provider (or use environment variable)
        """
        self.provider = provider or settings.default_provider
        self.api_key = api_key

        if self.provider == "anthropic":
            api_key = api_key or settings.anthropic_api_key or os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise ValueError(
                    "Anthropic API key not found. Set ANTHROPIC_API_KEY environment variable "
                    "or pass api_key parameter."
                )
            self.client = Anthropic(api_key=api_key)
            self.model = settings.anthropic_model

    def optimize(
        self,
        user_input: str,
        domain: str,
        intent: Optional[str] = None,
        context: Optional[Dict] = None
    ) -> Dict:
        """
        Optimize a user's rough prompt into a well-structured LLM prompt.

        Args:
            user_input: The user's rough prompt idea
            domain: The domain (programming, data_analysis, general)
            intent: The detected intent (optional)
            context: Additional context from interactive mode (optional)

        Returns:
            Dictionary with optimized prompt and metadata
        """
        # Build the system prompt based on domain
        system_prompt = self._build_system_prompt(domain, intent)

        # Build the user message
        user_message = self._build_user_message(user_input, domain, context)

        # Call the LLM API
        if self.provider == "anthropic":
            response = self._optimize_with_anthropic(system_prompt, user_message)
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")

        return {
            "optimized_prompt": response,
            "original_input": user_input,
            "domain": domain,
            "intent": intent,
            "provider": self.provider,
            "model": self.model
        }

    def _build_system_prompt(self, domain: str, intent: Optional[str] = None) -> str:
        """Build the system prompt for the optimizer LLM."""
        base_prompt = """You are an expert prompt engineer specializing in creating high-quality prompts for Large Language Models like ChatGPT, Claude, and others.

Your task is to transform rough, unstructured prompt ideas into clear, well-structured, and highly effective prompts that will generate the best possible responses from LLMs.

When optimizing prompts, you should:
1. Clarify the user's intent and desired outcome
2. Add necessary context and constraints
3. Structure the prompt logically with clear sections
4. Use specific, actionable language
5. Include relevant examples when helpful
6. Specify the desired output format
7. Make the prompt concise yet comprehensive
8. Ensure the prompt works across different LLM platforms

"""

        # Add domain-specific guidance
        if domain == Domain.PROGRAMMING:
            base_prompt += """
DOMAIN: Programming & Development

For programming prompts, ensure you:
- Specify the programming language and version
- Include relevant technical context (frameworks, libraries, environment)
- Define input/output requirements clearly
- Mention code quality expectations (readability, performance, testing)
- Specify any architectural or design pattern preferences
- Include error handling and edge case considerations
- Request code comments or documentation if appropriate
"""
        elif domain == Domain.DATA_ANALYSIS:
            base_prompt += """
DOMAIN: Data Analysis & Business

For data analysis prompts, ensure you:
- Specify the data format and structure
- Define the analysis objectives and metrics clearly
- Include business context and constraints
- Specify visualization preferences if applicable
- Define the target audience for the analysis
- Mention statistical methods or approaches if relevant
- Request interpretation of results in business terms
- Include data quality or preprocessing requirements
"""
        else:
            base_prompt += """
DOMAIN: General Purpose

Create a well-structured prompt that:
- Clearly states the task or question
- Provides necessary context
- Specifies the desired output format
- Includes any relevant constraints or preferences
"""

        if intent:
            base_prompt += f"\nUSER INTENT: {intent.replace('_', ' ').title()}\n"

        base_prompt += """
OUTPUT FORMAT:
Provide ONLY the optimized prompt, ready to be copied and used with any LLM. Do not include explanations, meta-commentary, or suggestions - just the final optimized prompt itself.
"""

        return base_prompt

    def _build_user_message(
        self,
        user_input: str,
        domain: str,
        context: Optional[Dict] = None
    ) -> str:
        """Build the user message for optimization."""
        message = f"Original rough prompt:\n{user_input}\n"

        if context:
            message += "\nAdditional context:\n"
            for key, value in context.items():
                if value:
                    message += f"- {key.replace('_', ' ').title()}: {value}\n"

        message += "\nPlease optimize this prompt to make it clear, specific, and effective for LLMs."

        return message

    def _optimize_with_anthropic(self, system_prompt: str, user_message: str) -> str:
        """Optimize using Anthropic's Claude API."""
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=settings.max_tokens,
                temperature=settings.temperature,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": user_message}
                ]
            )

            # Extract the text content from the response
            optimized_prompt = message.content[0].text

            return optimized_prompt.strip()

        except Exception as e:
            raise RuntimeError(f"Error calling Anthropic API: {str(e)}")

    def optimize_with_feedback(
        self,
        user_input: str,
        domain: str,
        feedback: str,
        previous_optimization: str
    ) -> Dict:
        """
        Re-optimize a prompt based on user feedback.

        Args:
            user_input: Original user input
            domain: Domain of the prompt
            feedback: User feedback on the previous optimization
            previous_optimization: The previously optimized prompt

        Returns:
            Dictionary with re-optimized prompt and metadata
        """
        system_prompt = self._build_system_prompt(domain, None)

        user_message = f"""Original input: {user_input}

Previous optimization:
{previous_optimization}

User feedback: {feedback}

Please create an improved version of the optimized prompt that addresses the user's feedback.
Provide ONLY the revised optimized prompt, ready to use."""

        if self.provider == "anthropic":
            response = self._optimize_with_anthropic(system_prompt, user_message)
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")

        return {
            "optimized_prompt": response,
            "original_input": user_input,
            "domain": domain,
            "feedback": feedback,
            "provider": self.provider,
            "model": self.model
        }
