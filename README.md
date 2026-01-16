# ModelFiles

This repository contains Ollama modelfiles for specialized AI assistants and tools for converting HuggingFace models to Ollama format.

## 📁 Repository Structure

```
ModelFiles/
├── modelfiles/              # Custom Ollama modelfiles
│   ├── saas-cto-engineer   # SaaS CTO/Senior Engineer assistant
│   ├── pr-review-engineer  # Thorough PR review assistant
│   └── README.md           # Detailed usage guide
└── convert/                 # HuggingFace to Ollama converter
    ├── convert_hf_to_ollama.py
    └── README.md           # Conversion tool guide
```

## 🚀 Quick Start

### Using the Modelfiles

1. **Install Ollama**: Download from [https://ollama.ai](https://ollama.ai)

2. **Create the models**:
   ```bash
   cd modelfiles
   ollama create saas-cto-engineer -f saas-cto-engineer
   ollama create pr-review-engineer -f pr-review-engineer
   ```

3. **Use them**:
   ```bash
   ollama run saas-cto-engineer
   # or
   ollama run pr-review-engineer
   ```

### Converting HuggingFace Models

Convert any HuggingFace model to Ollama:

```bash
cd convert
python convert_hf_to_ollama.py microsoft/phi-2
```

See the [convert/README.md](convert/README.md) for detailed instructions.

## 🤖 Available Assistants

### SaaS CTO Engineer
High-level technical guidance for building and scaling SaaS products. Acts as a CTO or senior engineer providing architectural advice, code improvements, and strategic technical decisions.

**Use for**: Architecture reviews, technical strategy, scalability planning, code improvements

### PR Review Engineer
Thorough pull request reviews ensuring code quality, proper testing, logging, comments, and documentation. Always requests additional context when needed.

**Use for**: Code reviews, ensuring PR completeness, validating test coverage, security checks

## 📚 Documentation

- **[modelfiles/README.md](modelfiles/README.md)** - Complete guide to using the Ollama modelfiles
- **[convert/README.md](convert/README.md)** - HuggingFace to Ollama conversion guide

## 🛠️ Requirements

- [Ollama](https://ollama.ai) - For running the modelfiles
- Python 3.7+ - For the conversion script
- HuggingFace CLI - For downloading models (`pip install huggingface_hub[cli]`)

## 📖 Examples

**Ask the CTO for architecture advice**:
```bash
ollama run saas-cto-engineer "How should I design a multi-tenant authentication system?"
```

**Get a thorough PR review**:
```bash
ollama run pr-review-engineer "Review this code change: [paste your diff]"
```

**Convert a HuggingFace model**:
```bash
python convert/convert_hf_to_ollama.py mistralai/Mistral-7B-v0.1
```

## 🤝 Contributing

Feel free to add more modelfiles or improve the conversion script!

## 📄 License

Open source - use freely for your projects. 
