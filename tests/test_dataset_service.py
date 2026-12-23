
import pandas as pd

from backend.services.dataset_services import analyze_and_clean_dataset


df = pd.DataFrame({
    "age": [22, "twenty-five", 150, 30, None, 30],
    "salary": [30000, 45000, -5000, 60000, None, 60000],
    "gender": ["Male", "Female", "Male", "Female", "Male", "Female"]
})

analysis, cleaned_df = analyze_and_clean_dataset(df)

print("\nANALYSIS:")
print(analysis)

print("\nCLEANED DATASET:")
print(cleaned_df)

print("\nORIGINAL DATASET:")
print(df)
