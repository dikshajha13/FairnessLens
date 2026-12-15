import pandas as pd 
import streamlit as st 

#importing csv file 
upload_file=st.file_uploader("upload CSV file",type=["csv"])

if upload_file is not None:
    df=pd.read_csv(upload_file)
    st.write(df.head())

else:
    print("error uploading file. check document type and try again")


#func to display the file
def display():
    st.write(df)

#func to get data info
def dataset_info(df):
    rows=df.shape[0]
    columns=df.shape[1]

#function to check missing values
def missing_value(df):
    miss_val=df.isnull().sum()
    return miss_val 

#func to check duplicate values
def duplicate_values(df):
    dup_val=df.duplicated().sum()
    return dup_val 