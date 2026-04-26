import numpy as np
import pandas as pd


customer_ids = np.arange(1, 1001)# 1000 unique customer IDs

products=["Laptop", "Smartphone", "Tablet", "Headphones", "Camera",
         "Smartwatch", "Printer", "Monitor", "Keyboard", "Mouse",
         "Speaker", "Router", "External Hard Drive", "USB Flash Drive",
         "Webcam", "Microphone", "Projector", "Gaming Console", "VR Headset", 
         "Drone"]

cities=["Ankara", "Istanbul", "Izmir", "BuRsa", "AdAna", "Gaziantep", "Konya", "AntAlya",
      "Kayseri", "MERsin", "Eskisehir", "Diyarbakir", "Samsun", "Denizli", "Sanliurfa",
      "Trabzon", "MAlatya", "Erzurum", "Van", "Batman", "Aydin"]

sales_amount=np.random.uniform(50, 2000, size=1000).round(2)# Random sales amounts between $50 and $2000

months=["January", "February", "March", "April", "May", "June", "july", "august",
        "September", "October", "November", "December"]

amount_of_nan=50
random_indices=np.random.choice(len(sales_amount), size=amount_of_nan, replace=False)# Randomly select indices to set as NaN
sales_amount[random_indices]=np.nan# Set the selected indices to NaN

amount_of_outliers=20
random_indices1=np.random.choice(len(customer_ids), size=amount_of_outliers, replace=False)# Randomly select indices to set as outliers
customer_ids[random_indices1]=customer_ids[random_indices1]*50# Set the selected indices to outliers by multiplying by 50

def generate_sales_data():
    data=pd.DataFrame({
        "CustomerID":customer_ids,
        "Product":np.random.choice(products, size=1000),
        "City":np.random.choice(cities, size=1000),
        "SalesAmount":sales_amount,
        "Month":np.random.choice(months, size=1000)
    })
    return data


if __name__=="__main__":
    data=generate_sales_data()
    print("Data Overview:")
    print(data.head(25))
    print("\nData Information:")
    print(data.info())





