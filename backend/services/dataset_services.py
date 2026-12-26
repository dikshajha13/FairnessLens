
import pandas as pd

from ml_engine import preprocessing, data_cleaning


def analyze_and_clean_dataset(df):
    """
    Analyse the original dataset, clean a separate copy,
    and return the analysis results and cleaned DataFrame.
    """

    # Preserve the original dataset
    original_df = df.copy()

    # 1. Dataset overview
    info, column_info = preprocessing.dataset_info(original_df)

    # 2. Missing values
    missing_values, missing_percentage = preprocessing.missing_value(
        original_df
    )

    # 3. Duplicate rows
    duplicate_count = preprocessing.duplicate_values(original_df)

    # 4. Detect invalid data types
    invalid_data = preprocessing.invalid_entries(original_df)

    # 5. Detect domain/range violations
    invalid_data2 = preprocessing.not_accepted_values(
        original_df,
        preprocessing.validation_rules
    )

    # 6. Create a separate cleaned DataFrame
    cleaned_df = data_cleaning.convert_invalid_to_nan(
        original_df,
        invalid_data,
        invalid_data2
    )

    # Convert configured numeric columns to numeric dtype
    for column, expected_type in preprocessing.expected_types.items():
        if column in cleaned_df.columns and expected_type == "numeric":
            cleaned_df[column] = pd.to_numeric(
                cleaned_df[column], errors="coerce"
            )

    # Fill any missing values introduced during conversion
    cleaned_df = data_cleaning.handle_missing_val(cleaned_df)

    # 7. Detect and handle outliers in numeric columns
    outlier_results = {}

    for column in cleaned_df.select_dtypes(include="number").columns:

        outliers, lower, upper = preprocessing.find_outliers(
            cleaned_df[column]
        )

        method_info = data_cleaning.select_best_method(
            cleaned_df,
            column,
            outliers
        )

        outlier_results[column] = {
            "count": int(outliers.sum()),
            "lower_bound": float(lower),
            "upper_bound": float(upper),
            "method": method_info["method"],
            "reason": method_info["reason"]
        }

        cleaned_df = data_cleaning.handle_outliers(
            cleaned_df,
            column,
            outliers,
            method=method_info["method"],
            lower=lower,
            upper=upper
        )

    # 8. Remove duplicate rows
    cleaned_df = data_cleaning.remove_duplicates(cleaned_df)

    # 9. Prepare analysis results
    analysis = {
        "dataset_info": info,
        "column_info": column_info.to_dict(orient="records"),
        "missing_values": {
            str(column): int(count)
            for column, count in missing_values.items()
        },
        "missing_percentage": float(missing_percentage),
        "duplicate_count": int(duplicate_count),
        "invalid_entries_count": sum(
            len(values) for values in invalid_data.values()
        ),
        "domain_violations_count": sum(
            len(values) for values in invalid_data2.values()
        ),
        "outliers": outlier_results,
        "original_rows": len(original_df),
        "cleaned_rows": len(cleaned_df),
        "retention_percentage": round(
        (len(cleaned_df) / len(original_df)) * 100, 2
        ) if len(original_df) > 0 else 0,
    }

    return analysis, cleaned_df
