# FairnessLens — Multi-Level ML Bias Detection, Model Evaluation & Explainability

**FairnessLens** is an open-source machine learning evaluation, multi-level bias auditing, and explainability platform designed to investigate how machine learning models perform, how they make decisions, and how demographic and sensitive attributes influence their predictions.

Unlike conventional model evaluation tools that focus primarily on predictive accuracy, FairnessLens examines the end-to-end decision-making process across the machine learning lifecycle. It brings together automated model comparison, multi-level bias detection, fairness evaluation, SHAP-based explainability, sensitive attribute impact analysis, and bias mitigation in a reproducible workflow.

The central objective is not simply to identify the most accurate model, but to understand **why** a model performs better, **how** it reaches its decisions, **where** disparities emerge or amplify, and **whether** its outcomes are fair across demographic groups.

> **Project Status:** Personal research and development project — initial architecture, documentation, and fairness metric specifications are being established.

---

## Table of Contents

- [Why FairnessLens Matters Today](#why-fairnesslens-matters-today)
- [What Makes FairnessLens Different](#what-makes-fairnesslens-different)
- [Understanding Model Decisions & Sensitive Attribute Impact](#understanding-model-decisions--sensitive-attribute-impact)
- [Project Objectives](#project-objectives)
- [Proposed Platform Features](#proposed-platform-features)
- [Model Comparison & Selection](#model-comparison--selection)
- [Initial Fairness Metrics](#initial-fairness-metrics)
- [Explainable AI — SHAP](#explainable-ai--shap)
- [Proposed Architecture](#proposed-architecture)
- [Technology Stack](#technology-stack)
- [Initial Benchmark Dataset](#initial-benchmark-dataset)
- [Repository Structure](#repository-structure)
- [Reproducibility & Responsible AI](#reproducibility--responsible-ai)
- [Project Vision](#project-vision)


---

## Why FairnessLens Matters Today

With AI-assisted development tools, automated machine learning frameworks, and pre-trained models, building and training predictive models is faster and more accessible than ever. Developers can train multiple algorithms, compare accuracy scores, and generate predictions with minimal friction.

However, building a model is not the same as understanding or validating its decisions. High overall accuracy does not guarantee fair or reliable outcomes. A model can absorb historical inequalities, rely on proxy features correlated with sensitive attributes, or produce systematically different outcomes across demographic groups.

FairnessLens focuses on six core questions:

- **Model selection:** Why was one model selected over another? Was the decision based only on accuracy, or were fairness, generalization, and other evaluation criteria considered?
- **Bias identification:** Where do potential disparities first appear? Were they present in the original dataset, introduced during preprocessing, or amplified during model training?
- **Decision explainability:** Which features influence a model's predictions, and how much does each feature contribute?
- **Sensitive attribute influence:** How do attributes such as sex, race, or age—and features associated with them—influence the overall decision?
- **Fairness validation:** Does the model produce comparable outcomes across demographic groups?
- **Bias mitigation:** Can identified disparities be reduced without introducing unacceptable losses in predictive performance?

These questions matter especially in high-impact domains such as recruitment, lending, healthcare, and education, where automated decisions can directly affect people's opportunities. FairnessLens helps teams move beyond picking the highest-scoring model to understanding **why** it performs well, **how** it decides, and **what trade-offs** come with selecting it.

---

## What Makes FairnessLens Different

**Core Research Focus — Multi-Level Bias Detection and Analysis**

Rather than checking fairness only after predictions are generated, FairnessLens investigates potential disparities across four stages of the ML lifecycle and examines how those stages relate to one another:

| Level | What FairnessLens Investigates |
| :--- | :--- |
| **Level 1 — Data-Level Bias** | Demographic representation, missing values, feature distributions, historical outcome disparities, and potential dataset imbalance. |
| **Level 2 — Model-Level Bias** | How different ML algorithms learn from the same data and whether their resulting fairness outcomes differ. |
| **Level 3 — Prediction-Level Bias** | Differences in predicted outcomes, selection rates, true positive rates, and false positive rates across demographic groups. |
| **Level 4 — Mitigation-Level Analysis** | Whether bias mitigation reduces measured disparities and how the intervention changes model performance and feature influence. |

### Why This Matters

Consider a recruitment dataset containing historical hiring decisions:

1. Unequal representation or historical outcome gaps in the dataset can be learned and reproduced by a model.
2. Different algorithms can learn different decision boundaries from the same data, producing distinct disparity profiles.
3. Even when a sensitive attribute is removed, correlated features can still carry information associated with that attribute.

FairnessLens investigates this progression by:

1. Examining demographic patterns in the original dataset.
2. Comparing how different algorithms learn and perform.
3. Measuring differences in their predictions across demographic groups.
4. Using SHAP to investigate the features influencing those predictions.
5. Testing how changes to sensitive attributes and feature configurations affect outcomes.
6. Applying mitigation techniques and comparing before-and-after results.

> **Important:** These levels identify where disparities can be observed. Statistical associations and model explanations alone do not establish the causal origin of bias.

---

## Understanding Model Decisions & Sensitive Attribute Impact

Understanding feature-level influence is central to FairnessLens. Sensitive attributes such as sex, race, and age may affect predictions directly when present, or indirectly through correlated proxy features even when omitted.

FairnessLens is designed to examine:

- How predictions differ across sensitive attribute groups.
- Whether including or excluding a sensitive attribute changes predictive performance and fairness.
- Whether other features act as proxies for sensitive attributes.
- How feature contributions differ across demographic groups.
- Whether feature configuration changes alter model decisions.
- How feature influence shifts after bias mitigation.

### Sensitive Attribute Impact Experiment

FairnessLens supports controlled comparisons across feature configurations:

1. Train a baseline model using the original feature set.
2. Train a comparable model with a selected sensitive attribute excluded.
3. Compare predictive performance and fairness metrics.
4. Investigate whether correlated features continue to influence predictions.
5. Use SHAP to examine changes in feature contributions.
6. Analyze how these changes affect the model's decisions.

Removing a sensitive attribute alone does not guarantee fairness, so the platform evaluates both direct effects and potential proxy pathways.

---

## Project Objectives

- Analyze datasets for demographic representation, missing values, and potential disparities.
- Train and compare multiple machine learning algorithms.
- Evaluate predictive performance alongside demographic fairness.
- Investigate disparities at multiple stages of the ML lifecycle.
- Explain why candidate models perform differently and how model selection criteria affect the final choice.
- Use SHAP for global and local model explanations.
- Examine the influence of sensitive attributes and potential proxy features.
- Apply appropriate bias mitigation techniques.
- Compare fairness and predictive performance before and after mitigation.
- Generate transparent, reproducible audit reports.

---

## Proposed Platform Features

| Module | Functionality |
| :--- | :--- |
| **Dataset Analysis** | Dataset validation, preprocessing, feature analysis, and demographic distribution analysis |
| **Model Training** | Train and compare candidate ML algorithms |
| **Model Selection** | Compare performance, fairness, and generalization to support transparent model selection |
| **Multi-Level Bias Detection** | Investigate disparities across data, model, prediction, and mitigation stages |
| **Fairness Evaluation** | Calculate demographic fairness metrics across sensitive groups |
| **Sensitive Attribute Analysis** | Examine the influence of sensitive attributes and potential proxies |
| **Explainable AI** | Generate global and local explanations using SHAP |
| **Bias Mitigation** | Experiment with pre-processing, in-processing, and post-processing approaches |
| **Audit Reports** | Generate comparative, reproducible evaluation reports |

---

## Model Comparison & Selection

FairnessLens compares multiple candidate algorithms across both predictive performance and fairness metrics:

- **Initial candidate models:** Logistic Regression, Decision Tree, Random Forest, XGBoost
- **Predictive performance metrics:** Accuracy, Precision, Recall, F1-score, ROC-AUC
- **Fairness metrics:** Demographic Parity Difference, Disparate Impact, Equal Opportunity Difference, Average Odds Difference

Rather than picking a model solely on top accuracy, FairnessLens surfaces trade-offs between accuracy, fairness, and generalization so selection criteria remain explicit and context-driven. There is no universally fairest or best model for every domain.

---

## Initial Fairness Metrics

FairnessLens will initially implement the following metrics:

| Metric | Purpose | Ideal Reference |
| :--- | :--- | :--- |
| **Demographic Parity Difference (DPD)** | Measures differences in positive prediction rates | `0` |
| **Disparate Impact (DI)** | Compares positive prediction rates between groups | `1` |
| **Equal Opportunity Difference (EOD)** | Measures differences in true positive rates | `0` |
| **Average Odds Difference (AOD)** | Compares differences in true and false positive rates | `0` |

Mathematical definitions, sign conventions, and edge-case handling are documented in `docs/FAIRNESS_METRICS.md`. No single metric establishes universal fairness; results must be interpreted alongside domain requirements and edge cases.

---

## Explainable AI — SHAP

FairnessLens integrates **SHAP (SHapley Additive exPlanations)** to inspect how features contribute to model decisions across global and local views, including:

- Global feature importance analysis.
- Local explanations for individual predictions.
- Comparison of feature contributions across demographic groups.
- Investigation of potentially sensitive proxy features.
- Explanation of how model behavior changes across feature configurations.
- Comparison of feature influence before and after bias mitigation.

SHAP complements statistical fairness metrics rather than replacing them; feature importance alone does not establish discrimination or causality.

---

## Proposed Architecture

```text
                  Dataset Input
                       |
                       v
                Data Validation
                       |
                       v
               Data Preprocessing
                       |
                       v
             Candidate Model Training
                       |
                       v
             Baseline Performance Tests
                       |
                       v
               Data-Level Analysis
                       |
                       v
               Model-Level Analysis
                       |
                       v
             Prediction-Level Analysis
                       |
                       v
                 SHAP Explanations
                       |
                       v
                Bias Mitigation
                       |
                       v
              Post-Mitigation Analysis
                       |
                       v
             Comparative Audit Report
```
The backend will expose platform functionality through REST APIs, while the frontend will provide an interactive interface for configuring experiments and exploring audit results.

Detailed architecture: [docs/ARCHITECTURE.md.]

---
## Technology Stack 
| Component | Technology |
| :--- | :--- |
| **Programming Language** | Python |
| **Data Processing** | Pandas, NumPy |
| **Machine Learning** | Scikit-learn, XGBoost |
| **Fairness Evaluation** | Fairlearn, AIF360 |
| **Explainability** | SHAP |
| **Backend** | FastAPI |
| **Frontend** | React, Tailwind CSS |
| **Database** | PostgreSQL |
| **Visualization** | Plotly |
| **Version Control** | Git, GitHub |
| **Deployment** | Docker |

---
## Initial Benchmark Dataset

**FairnessLens** will initially use the **UCI Adult Census Income Dataset**, which contains demographic and employment-related attributes commonly used for binary classification and algorithmic fairness experiments.

### Initial Experimental Objectives
* **Demographic Analysis:** Analyze demographic representation and feature distributions across subgroups.
* **Classification Task:** Predict whether an individual's annual income exceeds `$50K`.
* **Model Benchmarking:** Compare candidate classification algorithms on identical data splits.
* **Fairness Auditing:** Evaluate algorithmic fairness across selected sensitive attributes (initially `sex` and `race`).
* **Explainability:** Investigate global and local feature contributions using **SHAP**.
* **Mitigation Evaluation:** Compare model behavior, predictive accuracy, and fairness metrics before and after bias mitigation.

> *Note: Additional benchmark datasets may be introduced in later phases to evaluate how well the platform generalizes across different classification tasks and domains.*

---

## Repository Structure

```text
FairnessLens/
│
├── backend/
│   ├── api/
│   ├── core/
│   └── services/
│
├── ml_engine/
│
├── fairness_engine/
│
├── explainability/
│
├── datasets/
│   └── adult/
│
├── tests/
│
├── notebooks/
│
├── docs/
│   ├── ARCHITECTURE.md
│   └── FAIRNESS_METRICS.md
│
├── requirements.txt
├── .gitignore
└── README.md
```
## Reproducibility & Responsible AI
FairnessLens aims to make experiments reproducible and their assumptions transparent.

The implementation will work towards:

-Consistent train/test splits across candidate models.
-Explicit sensitive attributes and reference-group definitions.
-Documented preprocessing and model configurations.
-Reporting group-level rates alongside aggregate fairness metrics.
-Separating predictive performance from fairness evaluation.
-Reporting undefined metrics and small-group limitations rather than silently treating them as zero.
-Recording mitigation methods and before/after results.

Fairness metrics are context-dependent. No single metric or model explanation establishes universal fairness.

## Project Vision
FairnessLens aims to provide a systematic way to investigate how machine learning models learn from data, how their decisions differ across demographic groups, and how fairness interventions change model behaviour.

By bringing together model comparison, multi-level bias auditing, SHAP explainability, and mitigation evaluation, the platform seeks to make model assessment more transparent, interpretable, and reproducible.

