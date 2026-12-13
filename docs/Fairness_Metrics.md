# FairnessLens — Fairness Metrics Specification

## 1. Purpose

This document defines the initial statistical fairness metrics implemented in **FairnessLens**.

These metrics compare model outcomes across demographic groups defined by sensitive attributes. They complement predictive performance metrics and support systematic evaluation of potential algorithmic bias.

No single metric establishes universal fairness.

## 2. Notation and Conventions

Let:

| Symbol | Definition |
|---|---|
| $A$ | Sensitive attribute |
| $Y$ | Actual target |
| $\hat{Y}$ | Predicted target |
| $u$ | Unprivileged or comparison group |
| $p$ | Privileged or reference group |
| $Y=1$ | Positive actual outcome |
| $\hat{Y}=1$ | Positive predicted outcome |

For the initial Adult Income benchmark:

- **Positive outcome:** Income greater than \$50K.
- **Negative outcome:** Income less than or equal to \$50K.
- **Initial sensitive attributes:** `sex` and `race`.
- **Initial example comparison:** Female versus Male.

Group definitions must be configurable. The terms privileged and unprivileged are reference labels for metric calculation, not statements about the inherent status of a group.

**Sign convention:** All difference metrics use:

```math
\text{Difference} = \text{Rate}(u) - \text{Rate}(p)
```

A value of zero indicates equal measured rates between the selected groups.

---

## 3. Demographic Parity Difference (DPD)

### Purpose

Measures the difference in positive prediction rates between two demographic groups, regardless of their actual target labels.

### Formula

```math
DPD = P(\hat{Y}=1 \mid A=u) - P(\hat{Y}=1 \mid A=p)
```

The selection rate for a group is calculated as:

```math
SR(A=g) = \frac{\text{Number of Positive Predictions in } g}{\text{Total Observations in } g}
```

Therefore:

```math
DPD = SR(u) - SR(p)
```

### Interpretation

- $DPD=0$: Equal positive prediction rates.
- $DPD>0$: The comparison group has a higher positive prediction rate.
- $DPD<0$: The reference group has a higher positive prediction rate.

**Ideal reference: 0**

DPD does not account for actual target labels. Equal selection rates do not necessarily imply equal error rates or equal treatment in every context.

---

## 4. Disparate Impact (DI)

### Purpose

Compares the positive prediction rates of two demographic groups using a ratio rather than a difference.

### Formula

```math
DI = \frac{P(\hat{Y}=1 \mid A=u)}{P(\hat{Y}=1 \mid A=p)}
```

Equivalently:

```math
DI = \frac{SR(u)}{SR(p)}
```

### Interpretation

- $DI=1$: Equal positive prediction rates.
- $DI<1$: The comparison group has a lower positive prediction rate.
- $DI>1$: The comparison group has a higher positive prediction rate.

**Ideal reference: 1**

A value of $0.8$ is sometimes used as a screening threshold in employment contexts. However, it is not a universal fairness rule or proof of legal compliance.

### Edge Case

If the reference group's selection rate is zero, DI is undefined or infinite depending on the numerator.

FairnessLens must explicitly report this condition rather than silently replacing the result with zero.

---

## 5. Equal Opportunity Difference (EOD)

### Purpose

Measures the difference in true positive rates between two demographic groups.

It evaluates whether individuals who actually have the positive outcome are correctly identified at comparable rates.

### True Positive Rate (TPR)

```math
TPR = \frac{TP}{TP + FN}
```

Where:

- $TP$: True Positives.
- $FN$: False Negatives.

### Formula

```math
EOD = TPR(u) - TPR(p)
```

### Interpretation

- $EOD=0$: Equal true positive rates.
- $EOD>0$: The comparison group has a higher true positive rate.
- $EOD<0$: The reference group has a higher true positive rate.

**Ideal reference: 0**

If a group has no actual positive observations, its TPR is undefined.

---

## 6. Average Odds Difference (AOD)

### Purpose

Measures the average difference in true positive rates and false positive rates between two demographic groups.

It considers both types of classification errors and correct positive predictions.

### False Positive Rate (FPR)

```math
FPR = \frac{FP}{FP + TN}
```

Where:

- $FP$: False Positives.
- $TN$: True Negatives.

### Formula

```math
AOD = \frac{1}{2}\left[\left(FPR(u) - FPR(p)\right) + \left(TPR(u) - TPR(p)\right)\right]
```

### Interpretation

- $AOD=0$: The average of the two group-rate differences is zero.
- $AOD>0$: The comparison group has a higher average TPR/FPR.
- $AOD<0$: The reference group has a higher average TPR/FPR.

**Ideal reference: 0**

An AOD of zero can occur because the TPR and FPR differences cancel each other. Therefore, FairnessLens must also report both rate differences separately.

---

## 7. Required Group-Level Statistics

Every fairness audit must report the underlying group statistics alongside the calculated fairness metrics.

| Statistic | Definition |
|---|---|
| Group Size | Total number of observations in the group |
| Selection Rate | Fraction of positive predictions |
| TPR | Fraction of actual positives correctly predicted |
| FPR | Fraction of actual negatives incorrectly predicted |
| Precision | Fraction of positive predictions that are correct |
| Accuracy | Fraction of all predictions that are correct |

The platform should display the number of observations behind each calculated rate so users can interpret results from small demographic groups carefully.

### Additional Formulas

**Precision:**

```math
Precision = \frac{TP}{TP + FP}
```

**Accuracy:**

```math
Accuracy = \frac{TP + TN}{TP + TN + FP + FN}
```

---

## 8. Undefined Metrics and Edge Cases

The implementation must handle the following conditions:

- Missing sensitive attribute values.
- Groups with no observations.
- Groups with no actual positive observations.
- Groups with no actual negative observations.
- Zero reference selection rate for DI.
- Small demographic groups.
- Unexpected target labels.
- Invalid or missing predictions.

Undefined values must remain explicitly undefined. They must not be silently converted to zero.

The audit should retain relevant denominators and provide a reason whenever a metric cannot be calculated.

---

## 9. Evaluation Protocol

Fairness calculations must follow a consistent model evaluation procedure:

1. Split the dataset into training and test sets.
2. Fit preprocessing transformations using training data only.
3. Train candidate models using the same training partition.
4. Generate predictions on the held-out test set.
5. Calculate predictive performance metrics.
6. Calculate group-level statistics.
7. Calculate fairness metrics using explicitly configured demographic groups.
8. Record the dataset, model, and experiment configuration.
9. Compare candidate models under the same evaluation conditions.

Fairness calculations should use held-out predictions rather than training predictions when evaluating generalisation.

---

## 10. Interpretation Principles

FairnessLens follows these principles when presenting audit results:

- Fairness and predictive performance are separate evaluation dimensions.
- A high-accuracy model may still produce demographic disparities.
- A low DPD does not imply equal error rates.
- A favourable DI value does not establish fairness in every domain.
- SHAP explanations do not replace statistical fairness metrics.
- Removing a sensitive attribute does not guarantee fairness.
- Results depend on the target definition, group definitions, dataset, and domain context.

FairnessLens should present metrics together with their underlying group rates, sample sizes, and experiment assumptions.

---

## 11. References

1. Hardt, M., Price, E., & Srebro, N. (2016). *Equality of Opportunity in Supervised Learning.*
2. Verma, S., & Rubin, J. (2018). *Fairness Definitions Explained.*
3. [Fairlearn Documentation](https://fairlearn.org/)
4. [AI Fairness 360 Documentation](https://aif360.readthedocs.io/)

---

**Document Status:** Initial Specification  
**Project:** FairnessLens  
**Category:** Statistical Fairness Evaluation  
**Version:** 1.0
