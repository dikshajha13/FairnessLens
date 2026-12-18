
import pandas as pd

from ml_engine.work_flow import process_outliers


# TEST CASE 1: No outliers
print("\nTEST CASE 1: No Outliers")

df1 = pd.DataFrame({
    "age": [10, 11, 12, 13, 14, 15, 16, 17]
})

cleaned_df1, report1 = process_outliers(df1, "age")

assert report1["outlier_count"] == 0
assert report1["selected_method"] == "none"
assert cleaned_df1.equals(df1)

print("TEST CASE 1 PASSED")


# TEST CASE 2: Skewed data - Capping
print("\nTEST CASE 2: Capping")

df2 = pd.DataFrame({
    "salary": [10, 11, 12, 13, 14, 15, 16, 100]
})

cleaned_df2, report2 = process_outliers(df2, "salary")

assert report2["outlier_count"] > 0
assert report2["selected_method"] == "cap"
assert cleaned_df2["salary"].max() < 100

print("TEST CASE 2 PASSED")


# TEST CASE 3: Symmetric data - Median replacement
print("\nTEST CASE 3: Median Replacement")

df3 = pd.DataFrame({
    "marks": [10, 10, 10, 10, 10, 10, 10, 0, 20]
})

cleaned_df3, report3 = process_outliers(df3, "marks")

assert report3["outlier_count"] == 2
assert report3["selected_method"] == "median"
assert cleaned_df3["marks"].min() == 10
assert cleaned_df3["marks"].max() == 10

print("TEST CASE 3 PASSED")


print("\nALL TEST CASES COMPLETED!")
