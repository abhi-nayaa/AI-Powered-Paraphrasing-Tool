# AI-Powered Paraphrasing Tool

## 1. Project Overview
The AI-Powered Paraphrasing Tool is a Python-based application that uses deep learning and Natural Language Processing (NLP) to rewrite text while attempting to preserve its original meaning.

The system uses a pre-trained T5 transformer model to generate paraphrased text. It also includes grammar checking and evaluation features to assess the quality of the generated output.

## 2. Objectives
- To develop an AI-based text paraphrasing application.
- To preserve the original meaning while changing sentence structure and wording.
- To identify grammar and spelling mistakes.
- To evaluate paraphrased text using NLP evaluation metrics.

## 3. Technologies Used
- **Programming Language:** Python
- **Deep Learning Framework:** PyTorch
- **Transformer Model:** T5 (Vamsi/T5_Paraphrase_Paws)
- **NLP Library:** Hugging Face Transformers
- **Grammar Checking:** LanguageTool
- **Semantic Similarity:** Sentence Transformers
- **Evaluation Metrics:** BLEU and ROUGE

## 4. System Modules
1. **Text Preprocessing:** Cleans input text and removes unnecessary spaces.
2. **Text Paraphrasing:** Uses the T5 transformer model to generate alternative text.
3. **Grammar Checking:** Detects grammar and spelling issues and suggests corrections.
4. **Text Evaluation:** Calculates semantic similarity, BLEU, and ROUGE scores.
5. **Main Application:** Integrates all modules into a single console-based application.

## 5. Project Structure
- `main.py` – Main application.
- `paraphraser.py` – T5 paraphrasing model.
- `text_preprocessing.py` – Text cleaning.
- `grammar_checker.py` – Grammar checking and correction.
- `evaluation.py` – Evaluation metrics.
- `test_environment.py` – Checks installed libraries.
- `requirements.txt` – Project dependencies.
- `Models/` – Model-related files.
- `Outputs/` – Test results and outputs.

## 6. How to Run
1. Install Python.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install dependencies using:

   `pip install -r requirements.txt`

5. Run the application:

   `python main.py`

6. Enter the text and press Enter on an empty line to finish.

## 7. Evaluation
The application uses:
- **Semantic Similarity:** Measures how closely the paraphrased text retains the meaning of the original.
- **BLEU:** Measures word and phrase overlap.
- **ROUGE:** Measures lexical overlap between the original and generated text.

The initial tests produced semantic similarity scores between 0.9753 and 1.0000.

## 8. Limitations
- The model may sometimes generate text that is very similar to the original.
- Grammar correction may not identify or correct every grammatical error.
- BLEU and ROUGE scores are based on comparison with the original input and do not independently prove paraphrasing quality.
- The first execution requires downloading pre-trained models and may take additional time.

## 9. Future Enhancements
- Improve paraphrase diversity.
- Enhance grammar correction.
- Add human-written reference paraphrases for more reliable evaluation.
- Improve handling of long paragraphs.

## 10. Conclusion
The project demonstrates how transformer-based deep learning and NLP techniques can be combined to build a text paraphrasing application. It provides text preprocessing, paraphrase generation, grammar checking, and evaluation through a simple Python console interface.