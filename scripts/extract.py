import pandas as pd 
import os

raw_file_path = "D:\\Jayshree_Learning\\Prep\\Github\\python\\E-commerce-Sales-Data-Pipeline\\data\\raw\\orders.csv"

def extract(filepath):
    
    print(f"Loading data from {filepath}")
    
    df = pd.read_csv(filepath)
    
    print(f"How many rows loaded   : {len(df)}")
    print(f"Column names  : {list(df.columns)}")
    print(f"how many columns loaded : {len(df.columns)}")
    
    return df

def check_data(df):
    print("\n ---first 5 rows---")
    print(df.head(5))
    
    print("\n----data types----")
    print(df.dtypes)
    
    print("\n---Missing values-----")
    print(df.isnull().sum())
    
    print("\n----Basic stats-----")
    print(df.describe())
    
    
if __name__=="__main__":
    df = extract(raw_file_path)
    check_data(df)