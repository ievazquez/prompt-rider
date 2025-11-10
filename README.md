# Prompt Rider 🚀

Transform rough, unstructured prompt ideas into clear, well-structured, and high-performing prompts optimized for ChatGPT, Claude, and other Large Language Models.

## Features

- **Intelligent Domain Detection**: Automatically identifies whether your prompt is for programming/development or data analysis/business
- **Interactive Mode**: Step-by-step guidance to gather context and requirements
- **Lightning Fast**: Get optimized prompts in seconds
- **Multi-LLM Support**: Works with ChatGPT, Claude, and other popular LLMs
- **Persistent Storage**: Save and organize your optimized prompts for future use
- **Domain Expertise**: Specialized understanding of:
  - Programming & Development (code generation, debugging, architecture, etc.)
  - Data Analysis & Business (analytics, reporting, forecasting, etc.)
- **Flexible Interface**: Use direct mode for quick optimizations or interactive mode for detailed guidance

## Installation

### Prerequisites

- Python 3.8 or higher
- An Anthropic API key (for Claude) or OpenAI API key (for GPT)

### Install from source

```bash
# Clone the repository
git clone https://github.com/yourusername/prompt-rider.git
cd prompt-rider

# Install in development mode
pip install -e .
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

### API Key Setup

Prompt Rider uses Claude (Anthropic) by default to optimize your prompts. You need to set up your API key:

**Option 1: Environment Variable**

```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

**Option 2: .env File**

Create a `.env` file in your working directory:

```
ANTHROPIC_API_KEY=your-api-key-here
```

**For OpenAI (Optional)**

```bash
export OPENAI_API_KEY='your-api-key-here'
```

### Get an API Key

- **Anthropic (Claude)**: https://console.anthropic.com/
- **OpenAI (GPT)**: https://platform.openai.com/api-keys

## Usage

### Quick Start

The easiest way to get started is with interactive mode:

```bash
prompt-rider optimize --interactive
```

### Basic Commands

#### Optimize a Prompt (Direct Mode)

```bash
# Simple optimization
prompt-rider optimize "write a function to sort a list"

# Specify domain explicitly
prompt-rider optimize "analyze sales data" --domain data_analysis

# Use OpenAI instead of Anthropic
prompt-rider optimize "debug my code" --provider openai
```

#### Interactive Mode (Recommended)

```bash
# Start interactive mode
prompt-rider optimize --interactive

# Interactive mode with initial input
prompt-rider optimize "create a REST API" --interactive
```

#### Save Options

```bash
# Save in specific format
prompt-rider optimize "build a dashboard" --format json

# Save to custom location
prompt-rider optimize "write tests" --output my_prompts/testing.md

# Don't save (just display)
prompt-rider optimize "explain recursion" --no-save
```

### Managing Saved Prompts

#### List Saved Prompts

```bash
# List all saved prompts
prompt-rider list

# Filter by domain
prompt-rider list --domain programming

# Limit number of results
prompt-rider list --limit 5
```

#### View a Saved Prompt

```bash
prompt-rider show saved_prompts/programming/my_prompt.md
```

#### Delete a Prompt

```bash
prompt-rider delete saved_prompts/programming/old_prompt.md

# Skip confirmation
prompt-rider delete saved_prompts/programming/old_prompt.md --confirm
```

#### View Statistics

```bash
prompt-rider stats
```

### Configuration

View current configuration:

```bash
prompt-rider config
```

## Examples

### Example 1: Programming Prompt (Interactive)

```bash
$ prompt-rider optimize --interactive

Welcome to Prompt Rider Interactive Mode!
Let's create an optimized prompt together.

What would you like to create a prompt for?
> write a function to validate email addresses

[Analysis shows this is a Programming & Development task]

Gathering context for Programming & Development...

What programming language(s)? [Python]: Python
Are you using any specific frameworks or libraries? [y/N]: y
Which ones? re, email-validator
Target environment/platform? [General]: Web application
Any specific code quality requirements? [y/N]: y
Please specify: Include unit tests, add type hints, handle edge cases
...
```

### Example 2: Data Analysis Prompt (Direct)

```bash
$ prompt-rider optimize "analyze customer churn data and create predictions" --domain data_analysis

Detected domain: Data Analysis & Business

Optimizing your prompt...

[Displays optimized prompt ready for use with any LLM]

Prompt saved to: saved_prompts/data_analysis/analyze_customer_churn_data_20241110_143022.md
```

### Example 3: Quick Optimization

```bash
$ prompt-rider optimize "fix bug in authentication"

Detected domain: Programming & Development

Optimizing your prompt...

===============================================================
Original Input:
fix bug in authentication

Optimized Prompt:
[Detailed, structured prompt for debugging authentication issues]
===============================================================
```

## File Organization

Saved prompts are organized by domain:

```
saved_prompts/
├── programming/
│   ├── write_a_function_to_20241110_120000.md
│   └── debug_authentication_20241110_130000.md
├── data_analysis/
│   ├── analyze_sales_data_20241110_140000.md
│   └── create_forecast_model_20241110_150000.md
└── general/
    └── explain_concept_20241110_160000.md
```

## Interactive Mode Flow

1. **Input**: Provide your rough prompt idea
2. **Analysis**: Automatic domain and intent detection
3. **Context Gathering**: Answer domain-specific questions
4. **Optimization**: AI-powered prompt transformation
5. **Review**: See the optimized prompt
6. **Feedback** (Optional): Provide feedback for re-optimization
7. **Save**: Save the final prompt for future use

## Domain-Specific Features

### Programming & Development

When optimizing programming prompts, the tool considers:

- Programming languages and frameworks
- Code quality requirements (testing, documentation, style)
- Technical environment and constraints
- Architecture and design patterns
- Performance and security considerations

**Example contexts:**
- Code generation
- Debugging and troubleshooting
- Code review and refactoring
- Architecture design
- Testing strategies

### Data Analysis & Business

When optimizing data analysis prompts, the tool considers:

- Data formats and structures
- Analysis objectives and metrics
- Visualization requirements
- Target audience and communication style
- Statistical methods and approaches
- Business context and KPIs

**Example contexts:**
- Data exploration and cleaning
- Statistical analysis
- Predictive modeling
- Business intelligence reporting
- Data visualization

## Advanced Options

### Custom Model Configuration

Set custom models via environment variables:

```bash
export ANTHROPIC_MODEL="claude-3-5-sonnet-20241022"
export OPENAI_MODEL="gpt-4-turbo-preview"
```

### Custom Save Directory

```bash
export PROMPT_RIDER_SAVED_PROMPTS_DIR="/path/to/custom/directory"
```

Or in `.env`:

```
PROMPT_RIDER_SAVED_PROMPTS_DIR=/path/to/custom/directory
```

## Tips for Best Results

1. **Be Specific**: Even in rough form, include key details about what you want
2. **Use Interactive Mode**: For complex prompts, interactive mode helps gather all necessary context
3. **Iterate**: Use the feedback feature to refine prompts further
4. **Save and Reuse**: Build a library of optimized prompts for common tasks
5. **Review Output**: The optimized prompts are starting points - customize as needed

## Troubleshooting

### API Key Not Found

```
Error: Anthropic API key not configured.
```

**Solution**: Set the `ANTHROPIC_API_KEY` environment variable or create a `.env` file.

### Module Not Found

```
ModuleNotFoundError: No module named 'prompt_rider'
```

**Solution**: Install the package with `pip install -e .` from the project directory.

### Rate Limiting

If you encounter rate limiting errors, wait a moment and try again, or consider upgrading your API plan.

## Architecture

```
prompt_rider/
├── __init__.py          # Package initialization
├── cli.py               # Main CLI interface (Click)
├── analyzer.py          # Domain and intent detection
├── optimizer.py         # Prompt optimization (LLM API)
├── interactive.py       # Interactive mode interface
├── file_manager.py      # File saving/loading
└── config.py            # Configuration management
```

## Development

### Running Tests

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests (when available)
pytest
```

### Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Acknowledgments

- Built with [Click](https://click.palletsprojects.com/) for CLI interface
- Uses [Rich](https://rich.readthedocs.io/) for beautiful terminal output
- Powered by [Anthropic Claude](https://www.anthropic.com/) for prompt optimization
- Optional [OpenAI GPT](https://openai.com/) support

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Made with ❤️ by the Prompt Rider Team**

Transform your prompts, supercharge your AI interactions!
