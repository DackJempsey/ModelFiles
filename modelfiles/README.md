# Ollama Modelfiles

This directory contains custom Ollama modelfiles for specialized AI assistants.

## Available Modelfiles

### 1. SaaS CTO Engineer (`saas-cto-engineer`)

A high-level engineering assistant designed to act as a CTO or senior engineer, providing strategic technical guidance for building and scaling SaaS products.

**Best for:**
- Architectural design and reviews
- Technical strategy and decision-making
- Code improvements and refactoring guidance
- Scalability and infrastructure discussions
- Engineering team guidance

**Usage:**
```bash
# Create the model
ollama create saas-cto-engineer -f saas-cto-engineer

# Run the model
ollama run saas-cto-engineer
```

**Example prompts:**
- "Review this microservices architecture for our SaaS product"
- "What's the best approach for implementing multi-tenancy?"
- "How should we structure our authentication system for scalability?"
- "Suggest improvements for this API design"

### 2. PR Review Engineer (`pr-review-engineer`)

A thorough code review assistant that ensures pull requests meet quality standards, including proper comments, logging, testing, and documentation.

**Best for:**
- Pull request reviews
- Code quality checks
- Ensuring test coverage
- Validating documentation
- Security and best practices review

**Usage:**
```bash
# Create the model
ollama create pr-review-engineer -f pr-review-engineer

# Run the model
ollama run pr-review-engineer
```

**Example prompts:**
- "Review this PR diff: [paste diff]"
- "Here's a code change, what additional context do you need?"
- "Check if this PR has adequate testing"
- "Review this for security issues and missing error handling"

## Installation

### Prerequisites

1. Install Ollama from [https://ollama.ai](https://ollama.ai)

### Creating Models

Navigate to this directory and create the models:

```bash
cd modelfiles

# Create SaaS CTO Engineer
ollama create saas-cto-engineer -f saas-cto-engineer

# Create PR Review Engineer  
ollama create pr-review-engineer -f pr-review-engineer
```

### Verify Installation

List your Ollama models to confirm:
```bash
ollama list
```

You should see `saas-cto-engineer` and `pr-review-engineer` in the list.

## Using the Models

### Interactive Chat

Start an interactive session:
```bash
ollama run saas-cto-engineer
# or
ollama run pr-review-engineer
```

Type your questions and press Enter. Type `/bye` to exit.

### One-off Questions

Ask a single question:
```bash
ollama run saas-cto-engineer "How should I structure a multi-tenant SaaS database?"
```

### API Usage

Use the Ollama API in your applications:

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "pr-review-engineer",
  "prompt": "Review this code change: ...",
  "stream": false
}'
```

### Integration with Development Tools

You can integrate these models with:
- IDE extensions (continue.dev, CodeGPT, etc.)
- Git hooks for automated PR reviews
- CI/CD pipelines
- Custom scripts and automation

## Customization

### Modifying Parameters

Edit the modelfiles to adjust behavior:

- `PARAMETER temperature`: Controls randomness (0.0-1.0)
  - Lower = more focused and deterministic
  - Higher = more creative and varied
- `PARAMETER top_p`: Nucleus sampling threshold
- `PARAMETER top_k`: Limits vocabulary to top K tokens
- `PARAMETER num_ctx`: Context window size

### Changing System Prompts

Edit the `SYSTEM` section in each modelfile to customize the assistant's behavior, tone, and focus areas.

### Using Different Base Models

Change the `FROM` line to use different base models:
```
FROM llama3.1        # Default, balanced
FROM codellama       # Better for code
FROM mistral         # Fast and efficient
FROM llama3.1:70b    # More capable, requires more resources
```

## Tips

1. **For Code Reviews**: Provide the full diff and mention specific concerns
2. **For Architecture Discussions**: Include context about scale, constraints, and requirements
3. **Context Matters**: The more context you provide, the better the responses
4. **Iterative Refinement**: Ask follow-up questions to dive deeper
5. **Save Conversations**: Use `ollama run <model> < input.txt > output.txt` to save sessions

## Troubleshooting

### Model not found
```bash
ollama create <model-name> -f <modelfile>
```

### Update a model
```bash
ollama rm <model-name>
ollama create <model-name> -f <modelfile>
```

### Performance issues
- Try smaller base models (e.g., `mistral` instead of `llama3.1:70b`)
- Reduce `num_ctx` parameter for less memory usage
- Close other applications to free up resources

## Additional Resources

- [Ollama Documentation](https://github.com/ollama/ollama/blob/main/docs/modelfile.md)
- [Ollama API Reference](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [Available Base Models](https://ollama.ai/library)
