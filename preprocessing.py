import numpy as np
import pandas as pd
from data_generator import generate_sales_data


TAX_AMOUNT=0.18# Define a constant for the tax amount (18% tax)

def fill_missing_values(df: pd.DataFrame, column: str) -> pd.DataFrame:
    if column in df.columns:
        mean_value=df[column].mean()# Calculate the mean value of the specified column
        df[column].fillna(mean_value, inplace=True)# Fill missing values in the specified column with the mean value
    return df

def remove_outliers(df: pd.DataFrame, column: str) -> pd.DataFrame:
    try:
        if column in df.columns:
            Q1=df[column].quantile(0.25)# Calculate the first quartile (Q1) of the specified column
            Q3=df[column].quantile(0.75)# Calculate the third quartile (Q3) of the specified column
            IQR=Q3-Q1# Calculate the interquartile range (IQR)
            lower_bound=Q1-1.5*IQR# Calculate the lower bound for outliers
            upper_bound=Q3+1.5*IQR# Calculate the upper bound for outliers
            df=df[(df[column]>=lower_bound) & (df[column]<=upper_bound)]# Remove outliers from the specified column
        return df
    except KeyError:
        print(f"Column '{column}' not found in DataFrame")
        return df
    except Exception as e:
        print(f"An error occurred: {e}")
        return df

def standardize_text(df:pd.DataFrame, column:str) -> pd.DataFrame:
    try:
        if column in df.columns:
            df[column]=df[column].str.strip().str.capitalize()# Standardize text in the specified column by stripping whitespace and capitalizing the first letter
        return df
    except KeyError:
        print(f"Column '{column}' not found in DataFrame")
        return df
    except Exception as e:
        print(f"An error occurred: {e}")
        return df

def add_tax_column(df: pd.DataFrame, sales_column: str, tax_column: str) -> pd.DataFrame:
    try:
        if sales_column in df.columns:
            df["AmountWithTax"]=(df[sales_column]*(1+TAX_AMOUNT)).round(2)# Add a new column for the amount with tax by calculating the sales amount with the defined tax rate
            df["SalesAmount"]=df["SalesAmount"].round(2)# Round the sales amount to 2 decimal places
        return df
    except KeyError:
        print(f"Column '{sales_column}' not found in DataFrame")
        return df
    except Exception as e:
        print(f"An error occurred: {e}")
        return df

def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    df=fill_missing_values(df, "SalesAmount")# Fill missing values in the 'SalesAmount' column
    df=remove_outliers(df, "CustomerID")# Remove outliers from the 'CustomerID' column
    df=standardize_text(df, "City")# Standardize text in the 'City' column
    df=standardize_text(df, "Product")# Standardize text in the 'Product' column
    df=standardize_text(df, "Month")# Standardize text in the 'Month' column
    df=add_tax_column(df, "SalesAmount", "AmountWithTax")# Add a new column for the amount with tax based on the 'SalesAmount' column
    return df

if __name__=="__main__":
    data=generate_sales_data()# Generate sales data using the data generator function
    print("Original Data:")
    print(data.head(25))# Print the original data overview
    print("\nData Information:")
    print(data.info())# Print the original data information
    preprocessed_data=preprocess_data(data)# Preprocess the data using the defined preprocessing function
    print("\nPreprocessed Data:")
    print(preprocessed_data.head(25))# Print the preprocessed data overview
    print("\nPreprocessed Data Information:")
    print(preprocessed_data.info())# Print the preprocessed data information




