# HuggingFace to Ollama Converter

This directory contains tools to convert HuggingFace models to Ollama-compatible format.

## Prerequisites

1. **Ollama**: Install from [https://ollama.ai](https://ollama.ai)
2. **HuggingFace CLI**: Install with:
   ```bash
   pip install huggingface_hub[cli]
   ```

## Usage

### Basic Conversion

Convert a HuggingFace model to Ollama format:

```bash
python convert_hf_to_ollama.py <model_name>
```

**Examples:**

```bash
# Convert Microsoft Phi-2
python convert_hf_to_ollama.py microsoft/phi-2

# Convert Llama 2 7B Chat
python convert_hf_to_ollama.py meta-llama/Llama-2-7b-chat-hf

# Convert Mistral 7B
python convert_hf_to_ollama.py mistralai/Mistral-7B-v0.1
```

### Advanced Options

**Specify output directory:**
```bash
python convert_hf_to_ollama.py microsoft/phi-2 --output-dir ./my_models
```

**Skip model download (if already downloaded):**
```bash
python convert_hf_to_ollama.py microsoft/phi-2 --skip-download
```

**Create Modelfile only (don't import to Ollama):**
```bash
python convert_hf_to_ollama.py microsoft/phi-2 --no-create
```

## How It Works

The conversion script performs the following steps:

1. **Download**: Downloads the model from HuggingFace Hub using `huggingface-cli`
2. **Prepare**: Creates an Ollama Modelfile with appropriate parameters
3. **Import**: Uses `ollama create` to import the model into Ollama

## Supported Models

The script works with most HuggingFace models, including:
- Models with GGUF format (preferred for Ollama)
- Models with safetensors or PyTorch bin files

**Note**: For best performance with Ollama, use GGUF quantized versions when available (e.g., models from TheBloke).

## Troubleshooting

### "Ollama is not installed"
Install Ollama from [https://ollama.ai](https://ollama.ai)

### "HuggingFace CLI is not installed"
```bash
pip install huggingface_hub[cli]
```

### Large model downloads
Some models are very large (10GB+). Ensure you have sufficient disk space and a stable internet connection.

### Authentication required
Some models require HuggingFace authentication:
```bash
huggingface-cli login
```

## Manual Conversion

If you prefer to convert manually:

1. Download the model:
   ```bash
   huggingface-cli download <model_name> --local-dir ./model
   ```

2. Create a Modelfile:
   ```
   FROM ./model
   PARAMETER temperature 0.7
   ```

3. Import to Ollama:
   ```bash
   ollama create my-model -f Modelfile
   ```

## Tips

- **GGUF models**: Look for quantized GGUF versions (often by TheBloke) for better Ollama compatibility
- **Model size**: Start with smaller models (7B parameters) before trying larger ones
- **GPU memory**: Ensure your system has enough GPU/RAM for the model size
- **Quantization**: GGUF Q4 or Q5 quantizations offer good quality with smaller sizes
