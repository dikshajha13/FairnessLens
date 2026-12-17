import pandas as pd
from ml_engine import preprocessing

#handle missing values
def handle_missing_val(df,numerical="median",categorical="mode"):

    missing_columns=miss_val[miss_val>0].index
    
    for column in missing_columns:
        if pd.api.types.is_numeric_dtypes(df[column]):
            median_value=df[column].median()
            df[column]=df[column].fillna(median_value)

        else:
            mode_val=df[column].mode()

            if not mode_val.empty:
                df[column]=df[column].fillna(mode_val.iloc[0])

#removing duplicates
def remove_duplicates(df):
    df_drop_dup=df.drop_duplicates()

    return df_drop_dup

#handling outliers
def handle_outliers(df,column,outliers,method="cap"):
    if column not in df.columns:
        raise ValueError("column does not exist")

        if pd.api.type_is_numeric_dtype()

threshold_value = 0.12

#handling invalid entries 