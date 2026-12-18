from ml_engine import preprocessing
from ml_engine import data_cleaning


#outlier function working
def process_outliers(df, column):

    outliers, lower, upper = preprocessing.find_outliers(df[column])

    decision = data_cleaning.select_best_method(df, column, outliers)
    method=decision["method"]

    cleaned_df = data_cleaning.handle_outliers(
        df,
        column,
        outliers,
        method,
        lower,
        upper
    )

    report = {
        "column": column,
        "outlier_count": int(outliers.sum()),
        "outlier_percentage": round(decision["outlier_ratio"] * 100, 2),
        "selected_method": decision["method"],
        "reason": decision["reason"]
    }

    print(report)

    return cleaned_df, report