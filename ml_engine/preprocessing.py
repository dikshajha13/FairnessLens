import os
import pandas as pd 
import numpy as np

#importing csv file
def load_dataset(file_path): 

    if not os.path.isfile(file_path):
        raise FileNotFoundError("File does not exist")

    if not file_path.lower().endswith(".csv"):
        raise ValueError("Invalid file format. Please upload CSV file")
    
    if os.path.getsize(file_path)==0:
        raise ValueError("The uploaded CSV file is empty")

    try:
        df=pd.read_csv(file_path)

        if df.empty:
            raise ValueError("The CSV file contains no data")

        return df

    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file is empty or contains no column")

    except pd.errors.ParserError:
        raise ValueError("The CSV file has incorrect format")

#func to get data info
def dataset_info(df):
    rows=df.shape[0]
    columns=df.shape[1]

    column_info=pd.DataFrame({
        "Column Name": df.columns,
        "Data Type":df.dtypes.astype(str).values
    })

    info={"Rows":rows, 
    "Columns":columns, 
    "Shape":df.shape,
    }
    print(info)
    print(column_info)

    return info,column_info

#function to check missing values
def missing_value(df):
    miss_val=df.isnull().sum()
    total_missing_pct=df.isna().to_numpy().mean()*100
    return miss_val, total_missing_pct

#func to check duplicate values
def duplicate_values(df):
    dup_val=df.duplicated().sum()
    return dup_val 

#func to identify outliers-IQR
def find_outliers(series:pd.Series, multiplier: float=1.5)->tuple:
    if not isinstance(series, pd.Series):
        raise TypeError("Input must be a pandas Series")

    if not pd.api.types.is_numeric_dtype(series):
        raise TypeError("Column must be numerical")

    if not np.isfinite(multiplier) or multiplier <= 0:
        raise ValueError("Multiplier must be a positive finite number")

    clean = series.replace([np.inf, -np.inf], np.nan).dropna()

    if clean.empty:
        return pd.Series(False,index=series.index),None,None

    q1,q3=np.percentile(clean,[25,75])
    iqr=q3-q1
    lower=q1-multiplier*iqr
    upper=q3+multiplier*iqr
    outliers=(series<lower)|(series>upper)

    # Treat missing and infinite values as non-outliers
    outliers = outliers.fillna(False)
    outliers = outliers & np.isfinite(series)

    return outliers,lower,upper

    #inspection
    print(outliers)
    print(lower)
    print(upper)


#func to get statistical summary 
def mean_median_mode(df):
    numeric_df=df.select_dtypes(include=np.number)
    mean=numeric_df.mean().to_dict()
    median=numeric_df.median().to_dict()
    modes=df.mode().to_dict(orient="list")
    return mean,median,modes

def summary(df):
    numeric_df=df.select_dtypes(include=np.number)

    if numeric_df.empty:
        return{}

    summary_info={
        "min":numeric_df.min().to_dict(),
        "max":numeric_df.max().to_dict(),
        "std_dev":numeric_df.std().to_dict(),
        "variance":numeric_df.var().to_dict()
        }
    

    return summary_info



#func to idetify unique values 
def unique_values(df):
    unique_info={}

    for column in df.columns:
        unique_info[column]=df[column].dropna().unique().tolist()

    return unique_info


validation_rules={
    "age":{"min":0,"max":120},
    "salary":{"min":0},
    "work_hours":{"min":0,"max":168}
}

expected_types = {
    "age": "numeric",
    "salary": "numeric",
    "gender": "categorical"
}

#func to idetify invalid entries
def invalid_entries(df):
    invalid_values={}

    for column_name,expected_type in expected_types.items():
        if column_name not in df.columns:
            continue

        if expected_type=="numeric":
            column=df[column_name]

            def find_invalid_numeric_values(column):
                converted=pd.to_numeric(column,errors="coerce")
                converted_as_invalid=converted.isna()
                already_missing=column.notna()
                invalid=converted_as_invalid & already_missing

                invalid_data=column[invalid]

                return invalid_data

            invalid_data=find_invalid_numeric_values(column)

            if not invalid_data.empty:
                invalid_values[column_name]=invalid_data
                
        elif expected_type=="categorical":
            continue

    return invalid_values


    # Invalid entries based on domain rules
def not_accepted_values(df, validation_rules):

    invalid_data2 = {}

    for column_name in df.columns:
        column = df[column_name]

        if column_name in validation_rules:
            rules = validation_rules[column_name]

            for index, row_value in column.items():

                if pd.isna(row_value):
                    continue
                numeric_value = pd.to_numeric(row_value, errors="coerce")

                min_value = rules.get("min")
                max_value = rules.get("max")

                if pd.isna(numeric_value):
                    continue

                if ((min_value is not None and numeric_value < min_value) or
                    (max_value is not None and numeric_value > max_value)):

                    invalid_data2.setdefault(column_name, {})
                    invalid_data2[column_name][index] = row_value

    return invalid_data2
    




