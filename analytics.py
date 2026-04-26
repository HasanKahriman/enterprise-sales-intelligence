import numpy as np
import pandas as pd
from preprocessing import preprocess_data
from data_generator import generate_sales_data

# This function creates a performance matrix by normalizing the 'SalesAmount' column and adding it as a new column called 'Performance' in the DataFrame
def create_performance_matrix(df: pd.DataFrame) -> pd.DataFrame:
    try:
        performance_matrix=df["SalesAmount"].to_numpy()
        min_value=np.min(performance_matrix)
        max_value=np.max(performance_matrix)
        performance_matrix=((performance_matrix-min_value)/(max_value-min_value))*100# Normalize the sales amount to create a performance matrix
        df["Performance"]=(performance_matrix).round(2)# Add a new column for performance by rounding the normalized values to 2 decimal places
        return df
    except KeyError:
        print("Column 'SalesAmount' not found in DataFrame")
        return df
    except Exception as e:
        print(f"An error occurred: {e}")
        return df
# This function analyzes sales by city by grouping the data by 'City' and calculating total sales, average sales, and sales count for each city
def analyze_city_sales(df: pd.DataFrame) -> pd.DataFrame:
    try:
        city_sales=df.groupby("City").agg(total_sales=("SalesAmount", "sum"), average_sales=("SalesAmount", "mean"), sales_count=("SalesAmount", "count")).reset_index()# Analyze sales by city by grouping the data and calculating total sales, average sales, and sales count for each city
        return city_sales
    except KeyError:
        print("Column 'City' or 'SalesAmount' not found in DataFrame")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred: {e}")
        return pd.DataFrame()
# This function analyzes sales by product by grouping the data by 'Product' and calculating total sales, average sales, and sales count for each product
def analyze_product_sales(df: pd.DataFrame) -> pd.DataFrame:
    try:
        product_sales=df.groupby("Product").agg(total_sales=("SalesAmount","sum"),average_sales=("SalesAmount","mean"),sales_count=("SalesAmount","count")).reset_index()# Analyze sales by product by grouping the data and calculating total sales, average sales, and sales count for each product
        return product_sales
    except KeyError:
        print("Column 'Product' or 'SalesAmount' not found in DataFrame")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred: {e}")
        return pd.DataFrame()
 # This function analyzes sales by month by grouping the data by 'Month' and calculating total sales, average sales, and sales count for each month   
def analyze_monthly_sales(df:pd.DataFrame) -> pd.DataFrame:
    try:
        monthly_sales=df.groupby("Month").agg(total_sales=("SalesAmount","sum"),average_sales=("SalesAmount","mean"),sales_count=("SalesAmount","count")).reset_index()# Analyze sales by month by grouping the data and calculating total sales, average sales, and sales count for each month
        return monthly_sales
    except KeyError:
        print("Column 'Month' or 'SalesAmount' not found in DataFrame")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred: {e}")
        return pd.DataFrame()

def monthly_product_performance(df: pd.DataFrame) -> pd.DataFrame:
    try:
        monthly_product_sales = df.groupby(["Month", "Product"]).agg(total_sales=("SalesAmount", "count")).reset_index()
        
        max_index = monthly_product_sales.groupby("Month")["total_sales"].idxmax()
        min_index = monthly_product_sales.groupby("Month")["total_sales"].idxmin()
        
        monthly_max_product = monthly_product_sales.loc[max_index].rename(
            columns={"Product": "best_selling_product", "total_sales": "max_sale"}
        )
        
        monthly_min_product = monthly_product_sales.loc[min_index].rename(
            columns={"Product": "worst_selling_product", "total_sales": "min_sale"}
        )
        
        monthly_product = pd.merge(
            monthly_max_product[["Month", "best_selling_product", "max_sale"]],
            monthly_min_product[["Month", "worst_selling_product", "min_sale"]],
            on="Month"
        )
        
        return monthly_product

    except KeyError as e:
        print(f"KeyError: {e}")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred: {e}")
        return pd.DataFrame()

    
# The main block of code generates sales data, preprocesses it, creates a performance matrix, and performs analyses on sales by city, product, and month, printing the results for each analysis.
if __name__=="__main__":
    data=generate_sales_data()# Generate sales data using the data generator function
    preprocessed_data=preprocess_data(data)# Preprocess the generated data using the preprocessing function
    performance_data=create_performance_matrix(preprocessed_data)# Create a performance matrix from the preprocessed data
    print("Performance Data Overview:")
    print(performance_data.head(25))
    print("\nCity Sales Analysis:")
    city_sales_analysis=analyze_city_sales(performance_data)# Analyze sales by city and print the results
    print(city_sales_analysis)
    print("\nProduct Sales Analysis:")
    product_sales_analysis=analyze_product_sales(performance_data)# Analyze sales by product and print the results
    print(product_sales_analysis)
    print("\nMonthly Sales Analysis:")
    monthly_sales_analysis=analyze_monthly_sales(performance_data)# Analyze sales by month and
    print(monthly_sales_analysis)
    monthly_product=monthly_product_performance(performance_data)# Analyze product sales by month and get max and min sale product and its number of sold
    print("\nMonthly Product Analysis:")
    print(monthly_product)