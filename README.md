# 🛡️ Strix Security Coach

**AI-powered educational chatbot that transforms static Strix vulnerability reports into interactive learning conversations.**

---

## 🎯 What is This?

Security Coach is an innovative tool built for the **Strix Hackathon** that solves a critical problem:

**Problem:** Developers receive security vulnerability reports but don't learn from them.

**Solution:** An interactive AI coach that explains vulnerabilities, generates secure code examples, and answers follow-up questions.

---

## ✨ Key Features

### 📖 Explain Vulnerabilities
- Breaks down what the vulnerability is
- Explains why it's dangerous
- Shows real-world impact
- Provides code examples for fixes
- Recommends best practices

### 🔧 Generate Secure Code
- Supports 12+ programming languages
- Shows vulnerable vs. fixed code
- Explains what changed and why
- Production-ready examples

### 💬 Multi-turn Conversations
- Ask follow-up questions
- Get contextual answers
- Learn frameworks and patterns
- Stack-specific solutions

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Groq API key (free at https://console.groq.com/)
- A Strix vulnerability report (JSON format)

### Installation

```bash
# Clone the repo
git clone https://github.com/sawantudayan/strix-security-coach
cd strix-security-coach

# Set environment variables
export LLM_API_KEY='your-groq-api-key'
export STRIX_LLM='groq/llama-3.1-8b-instant'

# Run the coach
python -m coach --run-id your-strix-run
```

---

## 📊 Demo

Try the included demo with OWASP Juice Shop vulnerabilities:

```bash
# Show vulnerabilities
python -m coach --run-id juice-shop-demo

# Explain finding #1
python -m coach --run-id juice-shop-demo --explain 1

# Generate JavaScript fix
python -m coach --run-id juice-shop-demo --fix 2 --language javascript

# Ask a question
python -m coach --run-id juice-shop-demo --ask "How do I prevent XSS?" --vuln 2
```

---

## 📚 Usage

### Interactive Mode
```bash
python -m coach --run-id my-scan
# Then type: 1 (to explain finding), 2, etc.
```

### Explain a Vulnerability
```bash
python -m coach --run-id my-scan --explain 1
```

### Generate Code Fix
```bash
python -m coach --run-id my-scan --fix 1 --language python
python -m coach --run-id my-scan --fix 1 --language javascript
python -m coach --run-id my-scan --fix 1 --language go
```

### Ask a Question
```bash
python -m coach --run-id my-scan --ask "How do I fix this in Django?" --vuln 1
```

---

## 📂 File Structure

```
coach/
├── __init__.py           # Package exports
├── __main__.py           # CLI entry point
├── cli.py                # Command-line interface
├── coach.py              # Core coach engine
├── loader.py             # Load Strix vulnerability reports
├── prompts.py            # LLM system prompts
├── formatters.py         # Pretty-print output
└── README.md             # Module documentation

strix_runs/              # Demo vulnerability data
├── juice-shop-demo/
│   └── vulnerabilities.json
```

---

## 🛠️ Architecture

### SecurityCoach Class
The core engine that handles:
- Loading Strix vulnerability reports
- Maintaining conversation history per vulnerability
- Calling the LLM with contextual prompts
- Formatting responses

### LLM Integration
- **Default:** Groq (Llama 3.1 8B) - Free, unlimited
- **Also supports:** Anthropic Claude, OpenAI GPT
- Environment variable: `STRIX_LLM` (format: `provider/model`)

### Prompts
- System prompt focused on education
- Few-shot examples for quality responses
- Vulnerability context formatting

---

## 📈 Supported Languages

For code generation:
```
Python, JavaScript, Java, Go, C#, PHP, Ruby, Rust, Kotlin, Swift, 
TypeScript, Dart, Groovy, Scala, Clojure, Haskell, Elixir
```

---

## 💰 Cost

**Free!** Uses Groq's free tier API:
- Unlimited API calls
- No credit card required
- Instant responses

---

## 🤝 Integration with Strix

Works with any Strix scan output:
1. Run Strix: `strix --target .`
2. Get `vulnerabilities.json`
3. Place in: `strix_runs/{run-name}/vulnerabilities.json`
4. Run Coach: `python -m coach --run-id {run-name}`

---

## 🎯 Use Cases

### For Developers
- Learn why vulnerabilities matter
- Get code examples in your language
- Understand secure coding practices
- Ask framework-specific questions

### For Teams
- Teach security best practices
- Reduce security debt
- Knowledge sharing during code reviews
- Training and onboarding

### For Security Teams
- Automate security education
- Scale vulnerability explanations
- Provide contextual learning
- Track developer understanding

---

## 🏆 Why This Is Special

✅ **Interactive** - Not static reports  
✅ **Educational** - Teaches WHY, not just WHAT  
✅ **Practical** - Working code examples  
✅ **Contextual** - Explains actual vulnerabilities  
✅ **Free** - Zero infrastructure costs  
✅ **Fast** - Instant answers (<5 seconds)  
✅ **Scalable** - Works with any Strix output  
✅ **Multi-language** - 12+ programming languages  

---

## 🚀 Next Steps

1. **Try the demo:** `python -m coach --run-id juice-shop-demo`
2. **Read the docs:** See `coach/README.md`
3. **Run on your code:** `strix --target . && python -m coach`
4. **Share with your team:** Show them the magic!

---

## 📞 Questions?

See `coach/README.md` for detailed documentation.

---

## 🎉 Built For

**Strix Hackathon #1**

Turning vulnerability reports into learning experiences.

---

## 📄 License

This project is part of the Strix Hackathon and follows the same license as Strix (MIT).

---

**Ready to learn security the interactive way?** 🛡️
