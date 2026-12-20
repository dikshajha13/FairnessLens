
import pandas as pd
from ml_engine import preprocessing
from ml_engine import data_cleaning

# Sample dataset
df = pd.DataFrame({
    "age": [22, "twenty-five", 150, 30, None],
    "salary": [30000, 45000, -5000, 60000, None],
    "gender": ["Male", "Female", "Male", "Female", "Male"]
})

# Domain validation rules
validation_rules = {
    "age": {"min": 0, "max": 120},
    "salary": {"min": 0}
}

# Step 1: Identify datatype-invalid entries
invalid_data = preprocessing.invalid_entries(df)

# Step 2: Identify domain-invalid entries
invalid_data2 = preprocessing.not_accepted_values(
    df, validation_rules
)

print("1. Datatype-invalid entries:")
print(invalid_data)

print("\n2. Domain-invalid entries:")
print(invalid_data2)

# Step 3: Convert invalid entries to NaN
cleaned_df = data_cleaning.convert_invalid_to_nan(
    df, invalid_data, invalid_data2
)

print("\n3. After converting invalid entries to NaN:")
print(cleaned_df)

# Step 4: Handle missing values
final_df = data_cleaning.handle_missing_val(cleaned_df)

print("\n4. After handling missing values:")
print(final_df)
