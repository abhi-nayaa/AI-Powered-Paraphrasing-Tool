
import language_tool_python


# Initialize the English grammar checker
tool = language_tool_python.LanguageTool('en-US')


# Function to check grammar and spelling
def check_grammar(text):

    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    # Find grammar and spelling mistakes
    matches = tool.check(text)

    # Store detected errors
    errors = []

    for match in matches:

        error_details = {
            "message": match.message,
            "incorrect_text": match.context,
            "suggestions": match.replacements
        }

        errors.append(error_details)

    return errors


# Function to correct grammar and spelling
def correct_grammar(text):

    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    # Automatically correct detected mistakes
    corrected_text = tool.correct(text)

    return corrected_text


# Test the grammar checker
if __name__ == "__main__":

    sample_text = sample_text = "Artificial intelligence help people to solving problems."

    print("Original Text:")
    print(sample_text)

    # Check errors
    errors = check_grammar(sample_text)

    print("\nDetected Errors:")

    if errors:
        for error in errors:
            print("\nMessage:", error["message"])
            print("Context:", error["incorrect_text"])
            print("Suggestions:", error["suggestions"])
    else:
        print("No grammar mistakes found.")

    # Correct the sentence
    corrected_text = correct_grammar(sample_text)

    print("\nCorrected Text:")
    print(corrected_text)
