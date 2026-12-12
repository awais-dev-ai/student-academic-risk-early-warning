# Results summary - Student Academic Risk

Test set: 79 students, 26 at risk. Label 1 = at risk.

```
              Model  Accuracy  Precision (at risk)  Recall (at risk)  F1 (at risk)  False alarms  Missed at-risk
      Decision Tree     0.861                0.759             0.846         0.800             7               4
Logistic Regression     0.810                0.690             0.769         0.727             9               6
```

Selected model: Decision Tree (recall 0.846, precision 0.759, F1 0.800 on the at-risk class).
