
import torch
import transformers
import nltk
import sentence_transformers
import language_tool_python

print("All libraries imported successfully!")

print("PyTorch version:", torch.__version__)
print("Transformers version:", transformers.__version__)
print("NLTK version:", nltk.__version__)

# Check whether GPU is available
print("GPU available:", torch.cuda.is_available())
