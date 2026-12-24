#importing libraries
import pandas as pd
import numpy as np


df = pd.read_csv(r"C:\Users\rajav\OneDrive\Desktop\dubai_property_tracker\dubai_property_market_tracker\data\raw\dubai_property_transactions.csv")
print(df.head())

print(df.columns)

df = df.drop(columns=df.filter(regex=r'_ar$').columns)

print(df.shape)

print(df.isnull().sum())

print(df.info())

df["data_raw"]=df["instance_date"]
df['data_raw'].sample(20)

print(df["data_raw"].head(10))
print(df["data_raw"].sample(20, random_state=1))
df["instance_date"] = pd.to_datetime(df["instance_date"], format="%m/%d/%Y", errors="coerce")
print(df["instance_date"].isna().sum())

print(df["data_raw"].str.len().value_counts())

print(df["trans_group_en"].value_counts(dropna=False))
print(df.groupby(["trans_group_en", "procedure_name_en"]).size())

print("Total no. of records = ", len(df))
print("No. of unique transactions = ", df['transaction_id'].nunique())
print("Rows with repeated transaction IDs = ", df["transaction_id"].duplicated().sum())
print("Exact duplicate rows = ", df.duplicated().sum())
df = df.drop_duplicates()

print(df['reg_type_en'].nunique())
print(df['property_sub_type_en'].nunique())


numeric_cols = df.select_dtypes(include="number").columns
print(df[numeric_cols].lt(0).sum())

price_check = meter_sales_check = df.loc[:,'actual_worth']/df.loc[:,'procedure_area']
np.isclose(
    meter_sales_check,
    df["meter_sale_price"],
    rtol=1e-5,
    atol=0.01)

mean_worth=df['actual_worth'].mean()
median_worth=df['actual_worth'].median()
std_worth=df['actual_worth'].std()

worth_quantile_90 = df['actual_worth'].quantile(.90)
worth_quantile_95 = df['actual_worth'].quantile(.95)
worth_quantile_99 = df['actual_worth'].quantile(.99)

mean_meter_price=df['meter_sale_price'].mean()
median_meter_price=df['meter_sale_price'].median()
std_meter_price=df['meter_sale_price'].std()

meter_quantile_90 = df['meter_sale_price'].quantile(.90)
meter_quantile_95 = df['meter_sale_price'].quantile(.95)
meter_quantile_99 = df['meter_sale_price'].quantile(.99)

