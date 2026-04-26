import pandas as pd
import numpy as np
from data_generator import generate_sales_data
from preprocessing import preprocess_data
from analytics import create_performance_matrix, analyze_city_sales, analyze_product_sales, analyze_monthly_sales,monthly_product_performance

RISK_LIMIT=45000
def worst_performing_city(df:pd.DataFrame) -> str:
    try:
        city_sales=analyze_city_sales(df)# Analyze sales by city to get total sales for each city
        worst_city=city_sales.loc[city_sales["total_sales"].idxmin()]["City"]# Identify the city with the lowest total sales
        return worst_city
    except KeyError:
        print("Column 'City' or 'total_sales' not found in DataFrame")
        return ""
    except Exception as e:
        print(f"An error occurred: {e}")
        return ""
    
def best_performing_city(df:pd.DataFrame) -> str:
    try:
        city_sales=analyze_city_sales(df)
        best_city=city_sales.loc[city_sales["total_sales"].idxmax()]["City"]# Identify the city with the highest total sales
        return best_city
    except KeyError:
        print("Column 'City' or 'total_sales' not found in DataFrame")
        return ""
    except Exception as e:
        print(f"An error occurred: {e}")
        return ""

def best_performance_product(df:pd.DataFrame) -> str:
    try:
        product_sales=analyze_product_sales(df)# Analyze sales by product to get total sales for each product
        best_product=product_sales.loc[product_sales["total_sales"].idxmax()]["Product"]# Identify the product with the highest total sales
        return best_product
    except KeyError:
        print("Column 'Product' or 'total_sales' not found in DataFrame")
        return ""
    except Exception as e:
        print(f"An error occurred: {e}")
        return ""
    
def worst_performance_product(df:pd.DataFrame) -> str:
    try:
        product_sales=analyze_product_sales(df)
        worst_product=product_sales.loc[product_sales["total_sales"].idxmin()]["Product"]
        return worst_product
    except KeyError:
        print("Column 'Product' or 'total_sales' not found in DataFrame")
        return ""
    except Exception as e:
        print(f"An error occurred: {e}")
        return ""

def best_performance_month(df:pd.DataFrame) -> str:
    try:
        monthly_sales=analyze_monthly_sales(df)# Analyze sales by product to get total sales for each product
        best_month=monthly_sales.loc[monthly_sales["total_sales"].idxmax()]["Month"]# Identify the product with the highest total sales
        return best_month
    except KeyError:
        print("Column 'Month' or 'total_sales' not found in DataFrame")
        return ""
    except Exception as e:
        print(f"An error occurred: {e}")
        return ""
    
def worst_performance_month(df:pd.DataFrame) -> str:
    try:
        monthly_sales=analyze_monthly_sales(df)# Analyze sales by product to get total sales for each product
        worst_month=monthly_sales.loc[monthly_sales["total_sales"].idxmin()]["Month"]# Identify the product with the highest total sales
        return worst_month
    except KeyError:
        print("Column 'Month' or 'total_sales' not found in DataFrame")
        return ""
    except Exception as e:
        print(f"An error occurred: {e}")
        return ""

def find_risky(df:pd.DataFrame) -> dict:
    try:
        city_sales=analyze_city_sales(df)
        risky_bool=city_sales["total_sales"]<RISK_LIMIT
        risky_cities=city_sales[risky_bool].set_index("City")["total_sales"].to_dict()
        return risky_cities
    except KeyError:
        print("Column 'City' or 'total_sales' not found in DataFrame")
        return {}
    except Exception as e:
        print(f"An error occurred: {e}")
        return {}

def manager_report(df:pd.DataFrame):
    # --- BASIC KPI CALCULATIONS ---
    total_amount_of_sale=df["SalesAmount"].sum()
    total_sale=df["SalesAmount"].count()
    mean_sale=df["SalesAmount"].mean().round(2)
    # --- CUSTOMER METRICS ---
    unique_customers=df["CustomerID"].nunique()
    arpu=(total_amount_of_sale/unique_customers).round(2)

    # --- FUNCTION CALLS ---
    best_city=best_performing_city(df)
    worst_city=worst_performing_city(df)
    best_product=best_performance_product(df)
    worst_product=worst_performance_product(df)
    best_month=best_performance_month(df)
    worst_month=worst_performance_month(df)
    risky_cities=find_risky(df)

    print("="*50)
    print("📈 ORDERS AND SALES MANAGEMENT REPORT 📈")
    print("="*50)

    print("--------GENERAL INFORMATION--------")
    print("Total Amount of Sale:",total_amount_of_sale)
    print("Total Count of Sale:",total_sale)
    print("Mean Amount of Sale:",mean_sale)

    print("--------THE BEST(CHAMPIONS)--------")
    print("Best Performance City:",best_city)
    print("Best Performance Product:",best_product)
    print("Best Performance Month:",best_month)

    print("--------REQUIRING ATTENTION(LOW POINTS)--------")
    print("Worst Performance Month",worst_month)
    print("Worst Performance City:",worst_city)
    print("Worst Performance Product:",worst_product)

    print("--------RISK ANALYZE(FOR CITY)--------")
    if risky_cities:
        print("Attention! The following cities remained below the risk limit.")
        print("Risky Cities:")
        for city, amount in risky_cities.items():
            print(f" -{city}:{amount:,.2f}")
    else:
        print("There is not risky city.")
    
    print("--------CUSTOMER INSIGHTS--------")
    print("Total Unique Customer:",unique_customers)
    print("Avarage Revenue Per User (ARPU):",arpu)

    if "AmountWithTax" in df.columns:
        total_amount_with_tax=df["AmountWithTax"].sum()
        total_tax_payable=(total_amount_with_tax-total_amount_of_sale).round(2)
        print("--------FINANCIAL AND TAX SUMMARY--------")
        print("Net Amount of Sale (Excl. Tax):",total_amount_of_sale)
        print("Net Amount of Sale (Incl. Tax):",total_amount_with_tax)
        print("Total Tax Payable:",total_tax_payable)


    print("--------MONTHLY PRODUCT PERFORMANCE SUMMARY--------")
    print(monthly_product_performance(df).to_string(index=False))

def export_report_to_excel(performance_df, city_df, product_df, monthly_df, monthly_perf_df, filename="Sales_Analysis_Report.xlsx"):
    try:
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            performance_df.to_excel(writer, sheet_name='Main_Data_Performance', index=False)
            city_df.to_excel(writer, sheet_name='City_Analysis', index=False)
            product_df.to_excel(writer, sheet_name='Product_Analysis', index=False)
            monthly_df.to_excel(writer, sheet_name='Monthly_Trend', index=False)
            monthly_perf_df.to_excel(writer, sheet_name='Monthly_Best_Worst', index=False)
            
        print(f"\n✅ Success! All reports have been exported to '{filename}'")
    
    except Exception as e:
        print(f"❌ Error during Excel export: {e}")
    
if __name__=="__main__":
    data=generate_sales_data()# Generate sales data using the data generator function
    preprocessed_data=preprocess_data(data)# Preprocess the generated data using the preprocessing function
    performance_data=create_performance_matrix(preprocessed_data)# Create a performance matrix from the preprocessed data
    manager_report(performance_data)
