# FairnessLens — System Architecture

## 1. Overview

FairnessLens uses a modular pipeline to process datasets, train machine learning models, evaluate demographic fairness, apply mitigation techniques and generate audit reports.

Each component is designed to operate independently, making the system easier to test, extend and maintain.

## 2. End-to-End Workflow

```text
             DATASET INPUT
                   |
                   v
           DATA VALIDATION
                   |
                   v
          DATA PREPROCESSING
                   |
                   v
             MODEL TRAINING
                   |
                   v
          BASELINE EVALUATION
                   |
                   v
          FAIRNESS EVALUATION
                   |
                   v
            BIAS MITIGATION
                   |
                   v
        POST-MITIGATION TESTING
                   |
                   v
           COMPARATIVE REPORT
```

## 3. Component Responsibilities

### A. Dataset Input

Responsibilities:
- Accept CSV datasets.
- Validate file formats.
- Identify dataset dimensions and column types.
- Allow users to select the target variable.
- Allow users to identify sensitive attributes.

Output: Raw dataset and dataset configuration.

### B. Data Preprocessing

Responsibilities:
- Handle missing values.
- Remove duplicate records where appropriate.
- Encode categorical variables.
- Scale numerical features when required.
- Separate features, target and sensitive attributes.
- Prevent data leakage between training and testing.

Output: Prepared training and testing datasets with associated sensitive-attribute metadata.

### C. Model Training

Responsibilities:
- Support multiple classification algorithms.
- Train models using consistent data splits.
- Store model configurations.
- Generate predictions and prediction probabilities.
- Track model performance.

Initial models:
- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost

Output: Trained model, predictions and experiment configuration.

### D. Fairness Evaluation

Responsibilities:
- Calculate fairness metrics.
- Compare outcomes across demographic groups.
- Evaluate privileged and unprivileged groups.
- Identify disparities in prediction and error rates.
- Generate group-wise performance statistics.

Initial metrics:
- Demographic Parity Difference
- Disparate Impact
- Equal Opportunity Difference
- Average Odds Difference

Output: Fairness metrics and group comparison results.

### E. Bias Mitigation

Responsibilities:
- Apply selected fairness mitigation techniques.
- Support pre-processing, in-processing and post-processing approaches.
- Re-evaluate model predictions after mitigation.
- Compare fairness and predictive performance before and after mitigation.

Initial methods under consideration:
- Reweighing
- Fairness-constrained training
- Threshold optimization

Output: Mitigated model or predictions and comparative evaluation results.

### F. Evaluation Report

Responsibilities:
- Summarize dataset characteristics.
- Display predictive performance.
- Display fairness metrics.
- Compare demographic groups.
- Present explainability results.
- Compare baseline and mitigated models.
- Generate downloadable audit reports.

Output: Reproducible model audit report.

## 4. Proposed Software Layers

**Presentation Layer**
- React frontend
- Interactive dashboards
- Dataset configuration
- Visualization and reporting

**API Layer**
- FastAPI
- Request validation
- API endpoints
- Pipeline orchestration

**Processing Layer**
- Dataset preprocessing
- Model training
- Fairness evaluation
- Bias mitigation
- Explainability

**Persistence Layer**
- PostgreSQL
- Experiment metadata
- Audit history
- Model configurations and report references

## 5. Component Communication

The frontend communicates with the backend using REST APIs.

The backend coordinates the individual processing modules through Python service interfaces.

Proposed API endpoints:

| Method | Endpoint | Responsibility |
|---|---|---|
| POST | `/api/datasets/upload` | Upload dataset |
| GET | `/api/datasets/{id}` | Retrieve dataset information |
| POST | `/api/models/train` | Train model |
| POST | `/api/audits/run` | Run fairness evaluation |
| POST | `/api/mitigation/run` | Apply mitigation |
| GET | `/api/audits/{id}` | Retrieve audit results |
| GET | `/api/reports/{id}` | Retrieve generated report |

These endpoints are planned interfaces, not implemented functionality.

## 6. Design Principles

1. Modularity: Each processing component should have a clearly defined responsibility.
2. Reproducibility: Experiments should retain dataset versions, configurations and random seeds.
3. Separation of concerns: Model performance and fairness evaluation should remain separate.
4. Extensibility: New algorithms and fairness metrics should be addable without redesigning the entire platform.
5. Transparency: Every audit should document its assumptions, comparison groups and limitations.
6. Data integrity: Test data must not influence model training or preprocessing decisions.

## 7. Future Extensions

- Support additional dataset formats.
- Support externally trained models.
- Add model drift monitoring.
- Add custom fairness metrics.
- Integrate custom research-based mitigation methods.
- Support multiple sensitive attributes and intersectional analysis.

