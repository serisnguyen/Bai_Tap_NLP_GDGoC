# NLP Fundamentals

Two introductory natural language processing exercises completed in the GDG on Campus learning context. The notebooks demonstrate English and Vietnamese tokenization, followed by a baseline Vietnamese sentiment classification workflow.

## Notebooks

| Notebook | Contents |
|---|---|
| [01 — Tokenization](notebooks/01_tokenization.ipynb) | Whitespace splitting, NLTK English tokenization, Underthesea Vietnamese word segmentation and ambiguity examples |
| [02 — Text classification](notebooks/02_text_classification.ipynb) | Vietnamese student feedback, text cleaning, word segmentation, TF-IDF unigrams/bigrams, Multinomial Naive Bayes, Logistic Regression |

Both notebooks retain their original contents and stored outputs. Only paths and documentation are updated in the review branch; the original main branch remains unchanged.

## Run locally

Tested on Python 3.11.18 (Windows). Create a virtual environment and install the tested package versions from `requirements-lock.txt`. The shorter `requirements.txt` lists the main dependencies.

```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m nltk.downloader punkt punkt_tab
jupyter lab
```

Open the notebooks in order. The original notebooks contain pip installation cells for the notebook environment. If dependencies are already installed, skip those installation cells to avoid changing your environment. Internet access is required to download models/tokenizers and fetch the dataset.

## Dataset and evaluation

The second notebook retrieves [uitnlp/vietnamese_students_feedback](https://huggingface.co/datasets/uitnlp/vietnamese_students_feedback) via Hugging Face Datasets. It concatenates the original train and test splits, then creates a new 80/20 split with random seed 42. TF-IDF is fitted on the training partition and transformed on the test partition; the models are evaluated using accuracy, weighted F1 and classification reports.

This is a coursework split, not the official benchmark protocol. Results should not be compared directly with published benchmark scores. The repository does not redistribute the dataset; consult the dataset card for its terms and attribution.

## Verification and limitations

```bash
python scripts/check_notebooks.py
```

The check validates notebook JSON, expected code/markdown cells and Python syntax (excluding the original install commands). It does not execute cells or verify model performance. Both notebooks were executed successfully in a newly created Python 3.11.18 environment on Windows, using the tested lock file. Only inline `!pip install` commands were skipped because dependencies were already installed. Notebook files and stored original outputs remain unchanged. See [reproduction results](docs/reproduction.md).

To reproduce all code cells without editing the original notebooks:

```powershell
# A short cache path avoids legacy Windows path-length issues with Datasets 2.14.6.
$env:HF_HOME = "C:\workspace\gh-nlp-cache"
$env:HF_DATASETS_CACHE = "C:\workspace\gh-nlp-cache\ds"
python scripts/run_notebooks.py
```

Use your own short writable directory if needed; executed copies are saved to `qa-output/` and excluded from Git.

Methods are introductory baselines; no production or state-of-the-art claim is made.
