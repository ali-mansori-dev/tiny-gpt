import torch
from pathlib import Path

from tokenizer import CharTokenizer

# 1. Load dataset
dataset_path = Path("data/dataset.txt")
text = dataset_path.read_text(encoding="utf-8")


# 2. Create tokenizer
tokenizer = CharTokenizer(text)


# 3. Encode entire dataset
data = torch.tensor(tokenizer.encode(text), dtype=torch.long)


# 4. Define sequence length
block_size = 8


# 5. Create training samples
def get_batch(data, block_size, batch_size=4):

    # Random starting positions
    ix = torch.randint(len(data) - block_size - 1, (batch_size,))

    # Input sequences
    x = torch.stack([data[i : i + block_size] for i in ix])

    # Target sequences (shifted by one)
    y = torch.stack([data[i + 1 : i + block_size + 1] for i in ix])

    return x, y


# 6. Get a batch
x, y = get_batch(data, block_size)


# 7. Display results
print("Dataset length:", len(data))
print("Vocabulary size:", len(tokenizer.vocab))

print("\nInput shape:", x.shape)
print("Target shape:", y.shape)

print("\nInput:")
print(x)

print("\nTarget:")
print(y)

print("\nFirst sample decoded:")
print(tokenizer.decode(x[0].tolist()))

print("\nFirst target decoded:")
print(tokenizer.decode(y[0].tolist()))
