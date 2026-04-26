# Enterprise Sales Intelligence & Decision Support System
# This project is a modular analysis system that takes a company's data,cleans it,analyzes it and presents the information.
# File Structure:
# enterprise_sales_system/
# │
# ├── data_generator.py ---> Generate data
# ├── preprocessing.py ---> data cleaning process
# ├── analytics.py  ---> Analyzes data
# ├── reporting.py --->  Write Excel and Management report
# └── main.py ---> System flow
# Covered topics:
# Phyton core:string,list,variables,functions,for/while,scope,try/except,if/else,scope,round,dict
# Numpy:Indexing,Slicing,axis,random,uniform,choice,arange,min/max,
# Pandas:Series,DataFrame,Index,Multi-index,groupby,agg,merge,head,info,fillna,nunique,sum,mean,count
import pandas as pd
import numpy as np
from data_generator import generate_sales_data
from preprocessing import preprocess_data
from analytics import create_performance_matrix, analyze_city_sales, analyze_product_sales, analyze_monthly_sales,monthly_product_performance
from reporting import manager_report,worst_performing_city,best_performing_city,best_performance_product,worst_performance_product,best_performance_month,worst_performance_month,find_risky,export_report_to_excel

data=generate_sales_data()
print("--------DATA WAS GENERATED--------")
preprocessed_data=preprocess_data(data)
print("--------DATA CLEANED--------")
performance_data=create_performance_matrix(preprocessed_data)
manager_report(performance_data)

city_analysis = analyze_city_sales(performance_data)
product_analysis = analyze_product_sales(performance_data)
monthly_analysis = analyze_monthly_sales(performance_data)
monthly_perf = monthly_product_performance(performance_data)

export_report_to_excel(performance_data,city_analysis,product_analysis,monthly_analysis,monthly_perf)#to excel





