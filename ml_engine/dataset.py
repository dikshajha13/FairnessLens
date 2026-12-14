
"""
FairnessLens - Dataset Information

Stores basic metadata about supported datasets.
"""

SUPPORTED_DATASETS = {
    "adult": {
        "name": "Adult Census Income",
        "source": "UCI Machine Learning Repository",
        "target": "income",
        "sensitive_attributes": ["sex", "race"],
        "task": "binary_classification",
        "categorical_features": [
            "workclass",
            "education",
            "marital_status",
            "occupation",
            "relationship",
            "race",
            "sex",
            "native_country"
        ],
        "numerical_features": [
            "age",
            "fnlwgt",
            "education_num",
            "capital_gain",
            "capital_loss",
            "hours_per_week"
        ]
    }
}


def get_dataset_info(dataset_name):
    """
    Retrieve metadata for a supported dataset.
    """
    dataset_name = dataset_name.lower()

    if dataset_name not in SUPPORTED_DATASETS:
        raise ValueError(
            f"Unsupported dataset: {dataset_name}"
        )

    return SUPPORTED_DATASETS[dataset_name]
