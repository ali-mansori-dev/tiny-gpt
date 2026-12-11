from pathlib import Path


class CharTokenizer:
    def __init__(self, text):
        self.vocab = sorted(set(text))

        self.token_to_id = {char: idx for idx, char in enumerate(self.vocab)}

        self.id_to_token = {idx: char for char, idx in self.token_to_id.items()}

    def encode(self, text):
        return [self.token_to_id[char] for char in text]

    def decode(self, token_ids):
        return "".join(self.id_to_token[token_id] for token_id in token_ids)


# Load dataset
dataset_path = Path("data/dataset.txt")
text = dataset_path.read_text(encoding="utf-8")

# Create tokenizer
tokenizer = CharTokenizer(text)

# Test
sample = "The sky is blue."

encoded = tokenizer.encode(sample)
decoded = tokenizer.decode(encoded)

print("Vocabulary:", tokenizer.vocab)
print("Vocabulary size:", len(tokenizer.vocab))

print("\nOriginal text:", sample)
print("Encoded IDs:", encoded)
print("Decoded text:", decoded)
