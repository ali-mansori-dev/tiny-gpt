# Tiny GPT — Learning Project

A small, educational implementation of a character-level language model using Python and PyTorch.
The goal is to build the main pieces step by step: dataset, tokenizer, batches, embeddings,
self-attention, Transformer blocks, training, and text generation.

> This is a learning project, not a production-ready language model.

## Requirements

- Python 3.10 or newer
- pip
- A terminal (PowerShell on Windows, or Bash on Linux/macOS)

Python dependencies are listed in `requirements.txt`.

## Project structure

The project is expected to look like this:

```text
tiny-gpt/
├── data/
│   └── dataset.txt
├── tokenizer.py
├── dataset.py
├── model.py
├── train.py
├── generate.py
├── requirements.txt
└── README.md
```

Some Python files will be added as we build the model step by step.

## 1. Create and activate a virtual environment

Run these commands from the project root (`tiny-gpt/`).

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can use this command for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install dependencies

With the virtual environment activated:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 3. Check the installation

```bash
python -c "import torch, numpy; print('PyTorch:', torch.__version__); print('NumPy:', numpy.__version__)"
```

The project can run on a CPU. A GPU is not required for the exercises in this repository.

## 4. Prepare the dataset

Make sure `data/dataset.txt` exists. For the initial exercises, it can contain:

```text
The sky is blue.
The sun is bright.
I love programming.
Python is a programming language.
Machine learning is interesting.
Deep learning uses neural networks.
The sky is beautiful.
Python is useful for developers.
```

## 5. Run the current exercises

After creating the corresponding Python files, run them from the project root:

```bash
python tokenizer.py
python dataset.py
```

Run only the script for the stage you are currently studying. Later, when we add the model and training pipeline, the commands will be documented here.

## Troubleshooting

- **`python` is not recognized:** install Python and enable the option to add Python to `PATH`, then reopen the terminal.
- **`No module named torch` or `No module named numpy`:** activate `.venv` and run `python -m pip install -r requirements.txt`.
- **PowerShell activation is blocked:** use the `Set-ExecutionPolicy -Scope Process ...` command shown above.
- **Wrong Python environment:** check `python --version` and `python -m pip --version` after activating `.venv`.

## Learning roadmap

1. Dataset
2. Character-level tokenizer
3. Training samples and batches
4. Embedding layer
5. Self-attention
6. Transformer block
7. Output layer
8. Training: loss, backpropagation, and optimizer
9. Text generation
10. Save and load the model

We will implement and explain each stage incrementally.
