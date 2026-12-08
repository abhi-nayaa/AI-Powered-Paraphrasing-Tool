
# AI-Powered Paraphrasing Tool

# Import project modules
from text_preprocessing import preprocess_text
from paraphraser import paraphrase_text
from grammar_checker import check_grammar, correct_grammar

from evaluation import (
    calculate_similarity,
    calculate_bleu,
    calculate_rouge
)


# Display application title
def display_title():

    print("=" * 60)
    print("       AI-POWERED PARAPHRASING TOOL")
    print("=" * 60)

    print("Preserve Meaning | Improve Clarity | Check Quality")
    print("=" * 60)


# Main application function
def main():

    display_title()

    # Accept input from user
    print("\nEnter the text you want to paraphrase.")
    print("Press Enter on an empty line to finish:\n")

    lines = []

    while True:

        line = input()

        if not line.strip():
            break

        lines.append(line)

    original_text = "\n".join(lines)

    # Validate input
    if not original_text.strip():

        print("\nError: Please enter some text.")
        return

    try:

        # Step 1: Preprocessing
        print("\n[1] Preprocessing text...")

        cleaned_text = preprocess_text(original_text)

        print("Text preprocessing completed.")

        # Step 2: Paraphrasing
        print("\n[2] Generating paraphrased text...")

        generated_text = paraphrase_text(cleaned_text)

        print("Paraphrasing completed.")

        # Step 3: Grammar checking
        print("\n[3] Checking grammar and spelling...")

        errors = check_grammar(generated_text)

        print("Grammar checking completed.")

        print("\nDetected grammar/spelling errors:", len(errors))

        # Step 4: Grammar correction
        corrected_text = correct_grammar(generated_text)

        # Step 5: Evaluation
        print("\n[4] Evaluating paraphrased text...")

        similarity = calculate_similarity(
            cleaned_text,
            corrected_text
        )

        bleu_score = calculate_bleu(
            cleaned_text,
            corrected_text
        )

        rouge_scores = calculate_rouge(
            cleaned_text,
            corrected_text
        )

        # Step 6: Display final results
        print("\n" + "=" * 60)
        print("              PARAPHRASING RESULTS")
        print("=" * 60)

        print("\nORIGINAL TEXT:")
        print(cleaned_text)

        print("\nGENERATED PARAPHRASED TEXT:")
        print(generated_text)

        print("\nGRAMMAR-CORRECTED TEXT:")
        print(corrected_text)

        print("\n" + "-" * 60)
        print("              EVALUATION REPORT")
        print("-" * 60)

        print(
            "Semantic Similarity:",
            round(similarity, 4)
        )

        print(
            "BLEU Score:",
            round(bleu_score, 4)
        )

        print("\nROUGE Scores:")

        for metric, score in rouge_scores.items():

            print(metric, ":", round(score, 4))

        print("\n" + "=" * 60)
        print("          PROCESS COMPLETED SUCCESSFULLY")
        print("=" * 60)

    except Exception as e:

        print("\nAn error occurred:")
        print(e)


# Execute the application
if __name__ == "__main__":

    main()
