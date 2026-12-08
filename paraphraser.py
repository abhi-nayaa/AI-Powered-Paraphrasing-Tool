
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


# Load the pre-trained T5 paraphrasing model
MODEL_NAME = "Vamsi/T5_Paraphrase_Paws"

print("Loading T5 paraphrasing model...")

# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

# Load the trained model
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

# Set model to evaluation mode
model.eval()

print("T5 model loaded successfully!")


# Function to generate paraphrased text
def paraphrase_text(input_text):

    if not input_text or not input_text.strip():
        raise ValueError("Please enter some text to paraphrase.")

    # Add task prefix required by the model
    input_text = "paraphrase: " + input_text.strip()

    # Convert input text into tokens
    inputs = tokenizer(
        input_text,
        return_tensors="pt",
        max_length=512,
        truncation=True
    )

    # Generate paraphrased output
    with torch.no_grad():

        outputs = model.generate(
            inputs["input_ids"],
            attention_mask=inputs["attention_mask"],
            max_length=256,
            num_beams=5,
            no_repeat_ngram_size=2,
            early_stopping=True
        )

    # Convert generated tokens into readable text
    paraphrased_text = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return paraphrased_text


# Test the paraphrasing model
if __name__ == "__main__":

    sample_text = (
        "Artificial intelligence is transforming the world "
        "by helping people solve complex problems."
    )

    print("\nOriginal Text:")
    print(sample_text)

    result = paraphrase_text(sample_text)

    print("\nParaphrased Text:")
    print(result)
