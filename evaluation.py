
from sentence_transformers import SentenceTransformer
from sentence_transformers import util

from sacrebleu.metrics import BLEU
from rouge_score import rouge_scorer


# Load semantic similarity model
print("Loading evaluation model...")

similarity_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Evaluation model loaded successfully!")


# Function to calculate semantic similarity
def calculate_similarity(original_text, paraphrased_text):

    embeddings = similarity_model.encode(
        [original_text, paraphrased_text],
        convert_to_tensor=True
    )

    similarity = util.cos_sim(
        embeddings[0],
        embeddings[1]
    )

    return float(similarity.item())


# Function to calculate BLEU score
def calculate_bleu(original_text, paraphrased_text):

    bleu = BLEU()

    score = bleu.sentence_score(
        paraphrased_text,
        [original_text]
    )

    return score.score


# Function to calculate ROUGE score
def calculate_rouge(original_text, paraphrased_text):

    scorer = rouge_scorer.RougeScorer(
        ['rouge1', 'rouge2', 'rougeL'],
        use_stemmer=True
    )

    scores = scorer.score(
        original_text,
        paraphrased_text
    )

    return {
        "ROUGE-1": scores['rouge1'].fmeasure,
        "ROUGE-2": scores['rouge2'].fmeasure,
        "ROUGE-L": scores['rougeL'].fmeasure
    }


# Test evaluation metrics
if __name__ == "__main__":

    original = (
        "Artificial intelligence helps people "
        "solve complex problems."
    )

    paraphrased = (
        "AI assists individuals in solving "
        "difficult problems."
    )

    print("\nOriginal Text:")
    print(original)

    print("\nParaphrased Text:")
    print(paraphrased)

    # Calculate scores
    similarity = calculate_similarity(
        original,
        paraphrased
    )

    bleu_score = calculate_bleu(
        original,
        paraphrased
    )

    rouge_scores = calculate_rouge(
        original,
        paraphrased
    )

    # Display results
    print("\n--- Evaluation Results ---")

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
