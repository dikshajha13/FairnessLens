import pandas as pd
import numpy as np
from ml_engine import preprocessing

#handle missing values
def handle_missing_val(df,numerical="median",categorical="mode"):
    df=df.copy()
    
    miss_val,total_missing_pct=preprocessing.missing_value(df)
    missing_columns=miss_val[miss_val>0].index
    
    for column in missing_columns:
        if pd.api.types.is_numeric_dtype(df[column]):
            median_value=df[column].median()
            df[column]=df[column].fillna(median_value)

        else:
            mode_val=df[column].mode()

            if not mode_val.empty:
                df[column]=df[column].fillna(mode_val.iloc[0])
    return df

#removing duplicates
def remove_duplicates(df):
    df_drop_dup=df.drop_duplicates()

    return df_drop_dup


#selcting best method to handle outliers
def select_best_method(df,column,outliers,threshold_values=0.12):
    if column not in df.columns:
        raise ValueError("Column does not exist")

    if not isinstance(outliers,pd.Series):
        raise TypeError("Outliers must be a pandas series")
    
    if not outliers.index.equals(df.index):
        raise ValueError("Outliers mask index must match DataFrame index")
    
    if not np.isfinite(threshold_values) or threshold_values<0:
        raise ValueError("Threshold must be non-negative and finite")

    valid=df[column].replace([np.inf,-np.inf],np.nan).dropna()

    if valid.empty:
        return{
            "method":"none",
            "reason":"no valid observations available",
            "outlier_ratio":0.0
        }
    
    outlier_count=int(outliers.sum())
    outlier_ratio=outlier_count/len(valid)

    if outlier_count==0:
        return{
            "method":"none",
            "reason":"no outliers detected",
            "outlier_ratio":outlier_ratio
        }
    
    if pd.api.types.is_numeric_dtype(df[column]):
        skewness=valid.skew()

        if abs(skewness)>1:
            method="cap"
            reason="highly skewed numerical distribution; capping selected"

        else:
            method="median"
            reason="symmetric numerical distribution- median replacement selected"
        
    else:
        method="mode"
        reason="Categorical column - mode replacement selected"
    
    if outlier_ratio>threshold_values:
        reason+=". High outlier proportion; review recommended"

    return{
        "method":method,
        "reason":reason,
        "outlier_ratio":outlier_ratio
    }

#handling outliers
def handle_outliers(df,column,outliers,method="cap",lower=None,upper=None):

    if column not in df.columns:
        raise ValueError("column does not exist")

    if not isinstance(outliers, pd.Series):
        raise TypeError("Outliers must be a pandas Series")

    if not outliers.index.equals(df.index):
        raise ValueError("Outlier mask index must match DataFrame index")

    df = df.copy()

    if method == "cap":

        if lower is None or upper is None:
            raise ValueError("Capping requires lower and upper boundaries")

        df[column] = df[column].clip(lower=lower, upper=upper)

    elif method == "median":

        median = df[column].median()
        df[column] = df[column].mask(outliers, median)

    elif method == "mode":

        modes = df[column].mode()

        if modes.empty:
            return df

        df[column] = df[column].mask(outliers, modes.iloc[0])

    elif method == "none":
        return df

    else:
        raise ValueError("Invalid outlier handling method")

    return df

#handling invalid entries 
def convert_invalid_to_nan(df, invalid_data, invalid_data2):

    cleaned_df = df.copy()

    # Convert datatype-invalid values to NaN
    for column_name, values in invalid_data.items():
        cleaned_df.loc[values.index, column_name] = np.nan

    # Convert domain-invalid values to NaN
    for column_name, values in invalid_data2.items():
        cleaned_df.loc[list(values.keys()), column_name] = np.nan

    handle_cleaned_df=handle_missing_val(cleaned_df)

    return handle_cleaned_df

def process_outliers(df, column):

    outliers, lower, upper = preprocessing.find_outliers(df[column])

    decision = select_best_method(df, column, outliers)
    method=decision["method"]

    cleaned_df =handle_outliers(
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

#fully cleaned dataset
def clean_dataset(df, invalid_data=None, invalid_data2=None):

    cleaned_df = df.copy()

    if invalid_data is not None and invalid_data2 is not None:

        cleaned_df = convert_invalid_to_nan(
            cleaned_df,
            invalid_data,
            invalid_data2
        )

    cleaned_df = handle_missing_val(cleaned_df)
    cleaned_df = remove_duplicates(cleaned_df)

    numerical_columns = cleaned_df.select_dtypes(
        include="number"
    ).columns

    for column in numerical_columns:

        cleaned_df, report = process_outliers(
            cleaned_df,
            column
        )

    return cleaned_df


    


