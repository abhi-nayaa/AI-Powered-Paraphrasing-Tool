
import re


# Function to clean and preprocess input text
def preprocess_text(text):

    # Check whether input is empty
    if not text or not text.strip():
        raise ValueError("Input text cannot be empty.")

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove spaces before punctuation
    text = re.sub(r'\s+([.,!?;:])', r'\1', text)

    # Normalize repeated punctuation
    text = re.sub(r'([!?.,])\1+', r'\1', text)

    # Remove unnecessary spaces at the beginning and end
    text = text.strip()

    # Return cleaned text
    return text


# Test the preprocessing function
if __name__ == "__main__":

    sample_text = """
       ARTIFICIAL INTELLIGENCE   is changing the world.
       It helps people to solve complex problems!!!
    """

    cleaned_text = preprocess_text(sample_text)

    print("Original Text:")
    print(sample_text)

    print("\nPreprocessed Text:")
    print(cleaned_text)
