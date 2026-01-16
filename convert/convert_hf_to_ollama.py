#!/usr/bin/env python3
"""
HuggingFace to Ollama Model Converter

This script converts HuggingFace models to Ollama-compatible format.
It handles downloading models from HuggingFace and creating appropriate
Ollama modelfiles for importing them.

Usage:
    python convert_hf_to_ollama.py <model_name> [--output-dir OUTPUT_DIR]

Example:
    python convert_hf_to_ollama.py microsoft/phi-2
    python convert_hf_to_ollama.py meta-llama/Llama-2-7b-chat-hf --output-dir ./models
"""

import argparse
import os
import sys
import subprocess
import json
from pathlib import Path


def check_ollama_installed():
    """Check if Ollama is installed on the system."""
    try:
        result = subprocess.run(
            ["ollama", "--version"],
            capture_output=True,
            text=True,
            check=False
        )
        return result.returncode == 0
    except FileNotFoundError:
        return False


def check_huggingface_cli_installed():
    """Check if HuggingFace CLI is installed."""
    try:
        result = subprocess.run(
            ["huggingface-cli", "--version"],
            capture_output=True,
            text=True,
            check=False
        )
        return result.returncode == 0
    except FileNotFoundError:
        return False


def download_hf_model(model_name, output_dir):
    """
    Download a model from HuggingFace.
    
    Args:
        model_name: HuggingFace model identifier (e.g., 'microsoft/phi-2')
        output_dir: Directory to save the model
    
    Returns:
        Path to downloaded model directory
    """
    print(f"Downloading model {model_name} from HuggingFace...")
    
    model_path = Path(output_dir) / model_name.replace("/", "_")
    model_path.mkdir(parents=True, exist_ok=True)
    
    try:
        # Use huggingface-cli to download the model
        cmd = [
            "huggingface-cli",
            "download",
            model_name,
            "--local-dir", str(model_path),
            "--local-dir-use-symlinks", "False"
        ]
        
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"Model downloaded to {model_path}")
        return model_path
    
    except subprocess.CalledProcessError as e:
        print(f"Error downloading model: {e.stderr}")
        sys.exit(1)


def create_ollama_modelfile(model_name, model_path, output_dir):
    """
    Create an Ollama Modelfile for the converted model.
    
    Args:
        model_name: Name of the model
        model_path: Path to the model files
        output_dir: Directory to save the Modelfile
    
    Returns:
        Path to created Modelfile
    """
    print(f"Creating Ollama Modelfile...")
    
    modelfile_path = Path(output_dir) / f"Modelfile.{model_name.replace('/', '_')}"
    
    # Detect GGUF file if present
    gguf_files = list(Path(model_path).glob("*.gguf"))
    
    if gguf_files:
        # If GGUF file exists, use it directly
        model_file = gguf_files[0]
        from_line = f"FROM {model_file}"
    else:
        # Otherwise, reference the directory with safetensors/bin files
        from_line = f"FROM {model_path}"
    
    modelfile_content = f"""# Modelfile for {model_name}
# Converted from HuggingFace

{from_line}

PARAMETER temperature 0.7
PARAMETER top_p 0.9
PARAMETER top_k 40
PARAMETER num_ctx 4096

SYSTEM \"\"\"
You are a helpful AI assistant based on the {model_name} model.
\"\"\"
"""
    
    with open(modelfile_path, 'w') as f:
        f.write(modelfile_content)
    
    print(f"Modelfile created at {modelfile_path}")
    return modelfile_path


def create_ollama_model(modelfile_path, model_name):
    """
    Create an Ollama model from the Modelfile.
    
    Args:
        modelfile_path: Path to the Modelfile
        model_name: Name for the Ollama model
    """
    print(f"Creating Ollama model '{model_name}'...")
    
    try:
        ollama_model_name = model_name.replace("/", "-").lower()
        cmd = [
            "ollama",
            "create",
            ollama_model_name,
            "-f", str(modelfile_path)
        ]
        
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"Ollama model '{ollama_model_name}' created successfully!")
        print(f"You can now use it with: ollama run {ollama_model_name}")
        
    except subprocess.CalledProcessError as e:
        print(f"Error creating Ollama model: {e.stderr}")
        print("You can manually create the model using:")
        print(f"  ollama create {model_name.replace('/', '-').lower()} -f {modelfile_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Convert HuggingFace models to Ollama format"
    )
    parser.add_argument(
        "model_name",
        help="HuggingFace model name (e.g., microsoft/phi-2)"
    )
    parser.add_argument(
        "--output-dir",
        default="./converted_models",
        help="Output directory for converted models (default: ./converted_models)"
    )
    parser.add_argument(
        "--skip-download",
        action="store_true",
        help="Skip downloading if model already exists locally"
    )
    parser.add_argument(
        "--no-create",
        action="store_true",
        help="Don't automatically create the Ollama model (just prepare files)"
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("HuggingFace to Ollama Model Converter")
    print("=" * 60)
    
    # Check prerequisites
    if not check_ollama_installed():
        print("ERROR: Ollama is not installed.")
        print("Please install Ollama from: https://ollama.ai")
        sys.exit(1)
    
    if not check_huggingface_cli_installed() and not args.skip_download:
        print("ERROR: HuggingFace CLI is not installed.")
        print("Please install it with: pip install huggingface_hub[cli]")
        sys.exit(1)
    
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Download model if needed
    if not args.skip_download:
        model_path = download_hf_model(args.model_name, output_dir)
    else:
        model_path = output_dir / args.model_name.replace("/", "_")
        if not model_path.exists():
            print(f"ERROR: Model path {model_path} does not exist")
            sys.exit(1)
    
    # Create Modelfile
    modelfile_path = create_ollama_modelfile(
        args.model_name,
        model_path,
        output_dir
    )
    
    # Create Ollama model
    if not args.no_create:
        create_ollama_model(modelfile_path, args.model_name)
    else:
        print("\nModelfile created. To create the Ollama model manually, run:")
        print(f"  ollama create {args.model_name.replace('/', '-').lower()} -f {modelfile_path}")
    
    print("\n" + "=" * 60)
    print("Conversion complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
