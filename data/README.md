# Dataset: Student Performance (student-mat.csv)

**Source:** UCI Machine Learning Repository — *Student Performance* dataset
(<https://archive.ics.uci.edu/dataset/320/student+performance>)

**Authors:** Paulo Cortez and Alice Silva (2008), *Using Data Mining to Predict Secondary
School Student Performance*, in Proceedings of the 5th FUBUTEC Conference.

**Citation**

> P. Cortez and A. L. Silva. Using data mining to predict secondary school student
> performance. In A. Brito and J. Teixeira, editors, Proceedings of 5th FUture BUsiness
> TEchnology Conference (FUBUTEC 2008), pages 5–12, Porto, Portugal, April 2008.

**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0).

**File used:** `data/raw/student-mat.csv`, Mathematics course, 395 records × 33 columns,
semicolon (`;`) separated. Downloaded from the official UCI archive
(`https://archive.ics.uci.edu/static/public/320/student+performance.zip`, file
`student/student-mat.csv`) and stored unchanged. `scripts/download_data.py` reproduces the
download.

**Privacy:** the data contains no names, student numbers or other direct identifiers. The
original has been distributed for research and is used here for coursework only.

## Columns used by the model

| Column | Codebook meaning | Values |
|---|---|---|
| `G1` | first period grade | 0–20 |
| `failures` | past class failures | 0–3, with 4 meaning "3 or more" |
| `absences` | number of school absences | 0–93 |
| `studytime` | weekly study time | 1 = <2 h, 2 = 2–5 h, 3 = 5–10 h, 4 = >10 h |
| `higher` | wants to take higher education | yes / no (mapped to 1 / 0) |
| `G3` | final grade — **used only to build the target** | 0–20 |

The target is `at_risk = 1` when `G3 < 10`. In this file 265 students pass and 130 are at risk
(32.9%). `G2` (second period grade) exists in the file but is not used as a feature because it
is almost the final grade.

## Data quality notes

* 0 missing cells and 0 duplicate rows in the file as distributed.
* All grades lie within 0–20 and all counts are non-negative (asserted in the notebook).
* `failures` is top-coded at 4 and `absences` is right-skewed; the tree handles this
  natively and logistic regression uses standardised inputs.
