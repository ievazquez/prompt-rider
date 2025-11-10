# Quick Start Guide

Get started with Prompt Rider in under 5 minutes!

## 1. Install

```bash
cd prompt-rider
pip install -e .
```

## 2. Set Up API Key

Choose one:

**Option A: Environment Variable**
```bash
export ANTHROPIC_API_KEY='your-api-key'
```

**Option B: .env File**
```bash
cp .env.example .env
# Edit .env and add your API key
```

Get your API key: https://console.anthropic.com/

## 3. Run Your First Optimization

### Try Interactive Mode (Recommended)
```bash
prompt-rider optimize --interactive
```

### Or Use Direct Mode
```bash
prompt-rider optimize "write a Python function to calculate fibonacci numbers"
```

## 4. Explore More

```bash
# See all commands
prompt-rider --help

# View saved prompts
prompt-rider list

# Show statistics
prompt-rider stats

# Check configuration
prompt-rider config
```

## Common Commands

```bash
# Optimize with specific domain
prompt-rider optimize "analyze sales trends" --domain data_analysis

# Save in different format
prompt-rider optimize "build API" --format json

# Use custom output location
prompt-rider optimize "debug code" --output my_prompts/debug.md

# Don't save, just display
prompt-rider optimize "explain concept" --no-save
```

## Examples

### Programming Task
```bash
prompt-rider optimize "create a REST API for user management" --interactive
```

### Data Analysis Task
```bash
prompt-rider optimize "analyze customer churn and build prediction model" --interactive
```

### Quick Task
```bash
prompt-rider optimize "write unit tests for authentication module"
```

## Tips

1. **Start with Interactive Mode**: It guides you through gathering all necessary context
2. **Save Good Prompts**: Build a library of optimized prompts for reuse
3. **Specify Domain**: If auto-detection fails, use `--domain` flag
4. **Use Feedback Loop**: In interactive mode, refine prompts with feedback

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [examples/example_usage.md](examples/example_usage.md) for more examples
- Explore the saved prompts in `saved_prompts/` directory

## Troubleshooting

### "API key not configured"
Make sure you set `ANTHROPIC_API_KEY` environment variable or created a `.env` file

### "Module not found"
Run `pip install -e .` from the project directory

### Need Help?
```bash
prompt-rider --help
prompt-rider optimize --help
```

Happy optimizing! 🚀
