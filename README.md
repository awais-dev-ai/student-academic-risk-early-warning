# Early-Warning System for Student Academic Risk

**Repository:** <https://github.com/awais-dev-ai/student-academic-risk-early-warning>

A classifier flags students who are at risk of failing a Mathematics course, using only
information that is available early in the semester. It is intended as an early-warning
signal for support staff, not as a final judgement about a student.

## Dataset

* **Source:** UCI Machine Learning Repository — [Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance)
  (P. Cortez and A. Silva, 2008), file `student-mat.csv` (Mathematics course).
* **Size:** 395 student records, 33 columns. No names or student IDs are present.
* **Licence:** CC BY 4.0 — attribution kept in [`data/README.md`](data/README.md).
* **Label:** `at_risk = 1` when the final grade `G3 < 10` (out of 20); otherwise `0`.
  The raw file also ships `student-por.csv` in the archive; only the Maths file is used.

## Features

| Feature | Meaning | Why it is used |
|---|---|---|
| `G1` | first-period grade (0–20) | earliest in-course performance signal |
| `failures` | number of past failed classes | prior academic difficulty |
| `absences` | number of school absences | attendance and engagement |
| `studytime` | weekly study time (1–4) | study habit |
| `higher` | wants higher education (yes/no → 1/0) | motivation |

`G2` (second-period grade) is deliberately excluded: it is almost the final grade, so it
would inflate accuracy and destroy the early-warning purpose of the model.

## Models

Both classifiers are wrapped in a scikit-learn `Pipeline` so imputation and scaling are fitted
on the training data only:

* **Decision Tree** — `max_depth=4`, `min_samples_leaf=5`, `class_weight="balanced"`.
* **Logistic Regression** — median imputation → `StandardScaler` → `class_weight="balanced"`.

Split: stratified 80/20 (`random_state=42`). Evaluation: accuracy, precision, recall and F1 on
the at-risk class, plus 5-fold cross-validation and a confusion matrix.

## Results

Metrics on the 20% held-out test set (79 students, 26 of them at risk):

| Model | Accuracy | Precision (at risk) | Recall (at risk) | F1 (at risk) |
|---|---|---|---|---|
| **Decision Tree (selected)** | 0.861 | 0.759 | 0.846 | 0.800 |
| Logistic Regression | 0.810 | 0.690 | 0.769 | 0.727 |

The Decision Tree is selected because it detects more at-risk students (22 of 26 instead of
20 of 26) with a higher F1. Accuracy alone would not justify the choice — the 0.05 difference
is small — and the tree trades precision (7 of 29 alerts are false alarms) for recall, which is
the right trade-off for a screening tool. 5-fold cross-validation confirms that both models
generalise similarly (CV F1 0.754 vs 0.761), so the choice rests on recall and on the fact that
the tree's rules can be shown to an advisor. See
[`reports/results_summary.md`](reports/results_summary.md) and section 3–4 of the notebook.

## Repository structure

```
.
├── .gitattributes
├── .gitignore
├── data/
│   ├── raw/student-mat.csv      # original UCI file, semicolon separated
│   └── README.md                # source, citation, licence, column glossary
├── notebooks/
│   └── 01_student_risk_early_warning.ipynb
├── reports/
│   ├── figures/                 # confusion matrix, feature effects
│   ├── results_summary.md       # written by the notebook
│   └── git_history.txt          # commit history
├── scripts/
│   ├── download_data.py         # re-download the dataset from UCI
│   └── verify_notebook.py       # execute the notebook headless
├── requirements.txt
└── README.md
```

## How to run

```bash
python -m venv .venv                      # Python 3.12
.venv\Scripts\activate                    # Windows
pip install -r requirements.txt

# open and run all cells
jupyter notebook notebooks/01_student_risk_early_warning.ipynb

# or verify it runs top to bottom without errors
python scripts/verify_notebook.py
```

The notebook writes `reports/results_summary.md` and the figures in `reports/figures/`, so the
results in this README can be regenerated from scratch.

## Commit history

See [`reports/git_history.txt`](reports/git_history.txt).

## Limitations

* The model is mostly a restatement of the first-period grade (`G1` carries ~90% of the tree's
  importance), so it adds interpretation and reach, not new information.
* It was trained on one course in two Portuguese schools in 2005–06 and needs re-validation
  on local data before real use.
* It is a screening tool: predictions are probabilities from five crude features, and a flag
  should trigger human follow-up, never a decision about a student's future.
