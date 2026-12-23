
import os
import pandas as pd
import tempfile

from ml_engine import preprocessing
from ml_engine import data_cleaning


# --------------------------------
# 1. Create a sample CSV dataset
# --------------------------------

df = pd.DataFrame({
    "age": [22, "twenty-five", 150, 30, None, 30],
    "salary": [30000, 45000, -5000, 60000, None, 60000],
    "gender": ["Male", "Female", "Male", "Female", "Male", "Female"]
})

# Save temporary CSV
with tempfile.NamedTemporaryFile(
    mode="w", suffix=".csv", delete=False
) as temp:
    df.to_csv(temp.name, index=False)
    csv_path = temp.name


try:

    # --------------------------------
    # 2. Test CSV loading
    # --------------------------------

    print("\nTEST 1: CSV LOADING")

    dataset = preprocessing.load_dataset(csv_path)

    assert dataset is not None
    print("CSV loaded successfully")
    print(dataset)


    # --------------------------------
    # 3. Test dataset information
    # --------------------------------

    print("\nTEST 2: DATASET INFORMATION")

    info = preprocessing.dataset_info(dataset)

    print(info)


    # --------------------------------
    # 4. Test missing values
    # --------------------------------

    print("\nTEST 3: MISSING VALUES")

    missing, missing_percentage = preprocessing.missing_value(dataset)

    print("Missing values:")
    print(missing)
    print("Missing percentage:", missing_percentage)

    assert missing.sum() > 0


    # --------------------------------
    # 5. Test duplicate detection
    # --------------------------------

    print("\nTEST 4: DUPLICATE DETECTION")

    duplicates = preprocessing.duplicate_values(dataset)

    print("Duplicate rows:", duplicates)
    assert duplicates > 0


    # --------------------------------
    # 6. Test outlier detection
    # --------------------------------

    print("\nTEST 5: OUTLIER DETECTION")

    numeric_series = pd.Series([10, 12, 13, 14, 15, 100])

    outliers, lower, upper = preprocessing.find_outliers(
        numeric_series
    )

    print("Outlier values:")
    print(numeric_series[outliers])
    print("Lower bound:", lower)
    print("Upper bound:", upper)

    assert outliers.any()


    # --------------------------------
    # 7. Test invalid entry detection
    # --------------------------------

    print("\nTEST 6: INVALID ENTRY DETECTION")

    invalid_data = preprocessing.invalid_entries(dataset)

    print(invalid_data)

    assert "age" in invalid_data


    # --------------------------------
    # 8. Test domain validation
    # --------------------------------

    print("\nTEST 7: DOMAIN VALIDATION")

    invalid_data2 = preprocessing.not_accepted_values(
        dataset,
        preprocessing.validation_rules
    )

    print(invalid_data2)

    assert "age" in invalid_data2
    assert "salary" in invalid_data2


    # --------------------------------
    # 9. Test invalid conversion + imputation
    # --------------------------------

    print("\nTEST 8: INVALID CONVERSION AND IMPUTATION")

    cleaned_df = data_cleaning.convert_invalid_to_nan(
        dataset,
        invalid_data,
        invalid_data2
    )

    print(cleaned_df)

    assert cleaned_df.isnull().sum().sum() == 0

    # Valid categorical values should remain unchanged
    assert set(cleaned_df["gender"].unique()) == {"Male", "Female"}

    print("Invalid values handled successfully")


    # --------------------------------
    # 10. Test duplicate removal
    # --------------------------------

    print("\nTEST 9: DUPLICATE REMOVAL")

    final_df = data_cleaning.remove_duplicates(cleaned_df)

    print(final_df)

    assert not final_df.duplicated().any()

    print("Duplicate removal successful")


    print("\nALL PIPELINE TESTS COMPLETED!")


finally:
    os.remove(csv_path)
