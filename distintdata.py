import pandas as pd

df = pd.read_json(r"E:\usabilla\Coffe_sales_updated.json")

distinct_dates = df['Date'].nunique()

print(distinct_dates)