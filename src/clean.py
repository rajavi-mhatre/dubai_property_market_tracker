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
print(df.loc[df["instance_date"].isna(), "data_raw"])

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

calculated_price = df.loc[:,'actual_worth']/df.loc[:,'procedure_area']
price_match = np.isclose(
    calculated_price,
    df["meter_sale_price"],
    rtol=1e-5,
    atol=0.01)
print(price_match.mean())

df = df.dropna(subset=["instance_date"])
df = df[df["trans_group_en"]=="Sales"]
print(df[['procedure_name_en', 'reg_type_en']].value_counts())

df = df[(df['actual_worth'] > 0) & (df['procedure_area'] > 0)]

df['price_per_sqm'] = df.loc[:,'actual_worth']/df.loc[:,'procedure_area']