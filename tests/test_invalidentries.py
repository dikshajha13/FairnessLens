import pandas as pd
from ml_engine import preprocessing
from ml_engine import data_cleaning

# Sample dataset
df = pd.DataFrame({
    "age": [22, "twenty-five", 150, 30, None],
    "salary": [30000, 45000, -5000, 60000, None],
    "gender": ["Male", "Female", "Male", "Female", "Male"]
})

# Step 1: Identify datatype-invalid entries
invalid_data = preprocessing.invalid_entries(df)

# Step 2: Identify domain-invalid entries
invalid_data2 = preprocessing.not_accepted_values(
    df, preprocessing.validation_rules
)

# Step 3: Convert invalid entries to NaN
cleaned_df = data_cleaning.convert_invalid_to_nan(
    df, invalid_data, invalid_data2
)

print("\nAfter conversion:")
print(cleaned_df)

# Step 4: Handle missing values
final_df = data_cleaning.handle_missing_val(cleaned_df)

print("\nAfter imputation:")
print(final_df)
