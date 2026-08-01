# 🛡️ Strix Security Coach

**Transform vulnerability reports into learning opportunities.**

The Security Coach is an interactive educational tool that helps developers understand and fix vulnerabilities found by Strix. Instead of just reading a static report, developers have a conversation with an AI security expert.

## Features

- 🎓 **Educational Explanations** - Learn the "why" behind vulnerabilities, not just the "what"
- 💬 **Interactive Q&A** - Ask follow-up questions about specific findings
- 🔧 **Code Generation** - Get secure code examples in your language of choice
- 📚 **Best Practices** - Learn patterns to prevent similar vulnerabilities
- 💾 **Conversation History** - Chat history is maintained per vulnerability

## Installation

The coach is built into Strix. No additional installation needed.

## Usage

### Interactive Mode

```bash
# Start interactive coach with latest Strix run
python -m strix.coach

# Use a specific run
python -m strix.coach --run-id my-scan-20250731

# Specify custom LLM model
python -m strix.coach --model openai/gpt-5.4
```

### Non-Interactive Mode

```bash
# Explain a specific vulnerability
python -m strix.coach --explain 1

# Generate code fix in specific language
python -m strix.coach --fix 2 --language javascript

# Ask a question about a vulnerability
python -m strix.coach --ask "How do I fix this in Django?" --vuln 1
```

## Interactive Commands

Once in the coach, you can:

```
[1]        → Explain vulnerability #1
ask <q>    → Ask a question (requires selecting a vuln first)
fix <N>    → Show secure code fix for vulnerability #N
code <N> <lang> → Generate code in specific language
quit/exit  → Leave the coach
```

## Example Session

```
╔════════════════════════════════════════════════════════════════╗
║           🛡️  Strix Security Coach                             ║
║      Learn from your vulnerabilities. Get secure.              ║
╚════════════════════════════════════════════════════════════════╝

📋 Vulnerabilities (3 found):
  [ 1] 🔴 SQL Injection in /api/login           [CRITICAL]
  [ 2] 🟠 Reflected XSS in Search Results       [HIGH]
  [ 3] 🟡 Missing CSRF Protection               [MEDIUM]

💬 You: 1
📋 Explaining vulnerability #1...
🧑‍🏫 Coach:
SQL Injection is a critical vulnerability where attackers can manipulate 
your database queries by injecting malicious SQL code...

💬 You: How do I fix this in Python?
🧑‍🏫 Coach:
In Python, use parameterized queries (prepared statements)...

💬 You: code 1 python
🔧 Generating python code fix...
🧑‍🏫 Coach:
Here's how to fix SQL injection in Python:

BEFORE (Vulnerable):
```python
query = f"SELECT * FROM users WHERE email='{email}'"
result = db.execute(query)
```

AFTER (Secure):
```python
query = "SELECT * FROM users WHERE email=?"
result = db.execute(query, (email,))
```

💬 You: quit
👋 Stay secure!
```

## Environment Variables

The coach uses the same LLM configuration as Strix:

```bash
# Required: LLM API key
export LLM_API_KEY=sk-...

# Optional: Specify LLM model (default: anthropic/claude-opus-5)
export STRIX_LLM=openai/gpt-5.4

# Optional: Custom API endpoint
export LLM_API_BASE=https://...
```

## Supported Models

### Anthropic Claude (Recommended)
```bash
export STRIX_LLM=anthropic/claude-opus-5
export LLM_API_KEY=sk-ant-...
```

### OpenAI
```bash
export STRIX_LLM=openai/gpt-5.4
export LLM_API_KEY=sk-...
```

### Other Providers
The coach supports any model available through LiteLLM:
- Google Vertex AI: `vertex_ai/gemini-3-pro`
- Deepseek: `deepseek/deepseek-v4-pro`
- Ollama (local): `ollama/model-name`

## API Reference

### Loading Vulnerabilities

```python
from strix.coach import load_strix_run

run_data = load_strix_run("strix_runs/my-scan")
vulnerabilities = run_data["vulnerabilities"]
```

### Initializing the Coach

```python
from strix.coach import SecurityCoach

coach = SecurityCoach(vulnerabilities, model="anthropic/claude-opus-5")
```

### Coach Methods

```python
# Get educational explanation
explanation = coach.explain_vulnerability(0)

# Ask a question about a vulnerability
answer = coach.ask_question("How do I fix this?", 0)

# Generate secure code examples
code = coach.generate_fix(0, language="python")

# Clear conversation history
coach.clear_conversation(0)
```

## How It Works

1. **Load Strix Output** - Coach reads the `vulnerabilities.json` file from a Strix run
2. **Context Building** - Each vulnerability's context (description, code, impact, etc.) is formatted for the LLM
3. **System Prompt** - Coach uses a specialized system prompt focused on education and secure coding
4. **Multi-Turn Chat** - Conversation history is maintained per vulnerability for context
5. **Code Generation** - The coach can generate language-specific secure code examples

## Tips for Best Results

1. **Be Specific** - Ask about your specific framework or language
2. **Follow Up** - Ask clarifying questions if explanations aren't clear
3. **Review Code** - Test generated code examples before using them
4. **Learn the Why** - Focus on understanding root causes, not just fixes
5. **Ask for Examples** - Request code examples in your specific language

## Troubleshooting

### "LLM_API_KEY not set"
```bash
# Set your API key
export LLM_API_KEY=your_api_key_here
```

### "No vulnerabilities found"
Make sure you've run a Strix scan first:
```bash
strix --target ./app
```

### "Invalid model name"
Check supported models:
```bash
python -m strix.coach --help
```

### Slow responses
- Check your API rate limits
- Some models are slower than others
- Try with a faster model: `--model anthropic/claude-fable-5`

## Integration with Strix

The coach can be integrated into the main Strix CLI as a subcommand:

```bash
# Future: Will be available as
strix coach
strix coach --run-id my-scan
strix coach --explain 1
```

## Contributing

The coach system is extensible. You can:
- Customize the system prompt in `prompts.py`
- Add new coach methods in `coach.py`
- Extend formatting in `formatters.py`
- Add new CLI commands in `cli.py`

## License

Same as Strix (Apache 2.0)
