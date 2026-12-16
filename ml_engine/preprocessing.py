import os
import pandas as pd 
import numpy as np
import statistics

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

    return info

#function to check missing values
def missing_value(df):
    miss_val=df.isnull().sum()
    return miss_val 

#func to check duplicate values
def duplicate_values(df):
    dup_val=df.duplicated().sum()
    return dup_val 

#func to identify outliers-IQR
def find_outliers(series:pd.Series, multiplier: float=1.5)->pd.Series:
    if not pd.api.types.is_numeric_dtype(series):
        raise TypeError("Column must be numerical")

    clean=series.dropna()

    if clean.empty:
        return pd.Series(False,index=series.index)

    q1,q3=np.percentile(clean,[25,75])
    iqr=q3-q1
    lower=q1-multiplier*iqr
    upper=q3+multiplier*iqr
    return(series<lower)|(series>upper)


#func to get statistical summary 
def mean_median_mode(df):
    mean=df.mean()
    median=df.median()
    modes=df.mode().tolist()
    return mean,median,modes

def summary(df):
    summary_info={
        "min":min(df),
        "max":max(df),
        "std_dev":statistics.stdev(df) if len(df)>1 else None,
        "variance":statistics.variance(df) if len(df)>1 else None
        }
    

    return summary_info



#func to idetify unique values 
def unique_values(df):
    unique_info={}

    for i in df.columns:
        unique_info[i]=df[i].unique()

    return unique_info



