# Reproduction report

Tested on 27 December 2026 (Vietnam time), Windows with Python 3.11.18. Dependencies were installed in a new isolated virtual environment. Both original notebook files, including stored outputs, are unchanged.

| Check | Result |
|---|---|
| Notebook JSON and code syntax | 2 notebooks, 9 code cells passed |
| Tokenization notebook | 3 code cells executed, no error outputs |
| Text classification notebook | 6 code cells executed, no error outputs |

The original environment-install commands were skipped when running the notebooks because dependencies were preinstalled. The notebooks executed with a fresh kernel. The first attempt at dataset generation encountered a Windows path-length issue; using a short Hugging Face cache path resolved it. A console encoding error occurred after the executed notebook had been saved; inspection of the saved outputs confirmed all code cells executed with no errors.

## Observed metrics

| Model | Accuracy | Weighted F1 |
|---|---:|---:|
| Multinomial Naive Bayes | 0.874957 | 0.857199 |
| Logistic Regression | 0.904419 | 0.892592 |

Results come from the actual rerun of the second notebook (its merged train/test dataset, random 80/20 split with seed 42). These are coursework baseline results, not the official benchmark; not a claim of generalization to new datasets. Metric variation is possible on other package or data versions. The data itself is not redistributed here.
