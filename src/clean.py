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

df['data_raw']=df['instance_date']
df['data_raw'].sample(20)

print(df['data_raw'].head(10))
print(df['data_raw'].sample(20, random_state=1))
df['instance_date'] = pd.to_datetime(df['instance_date'], format='%m/%d/%Y', errors='coerce')
print(df['instance_date'].isna().sum())
print(df.loc[df['instance_date'].isna(), 'data_raw'])

print(df['data_raw'].str.len().value_counts())

print(df['trans_group_en'].value_counts(dropna=False))
print(df.groupby(['trans_group_en', 'procedure_name_en']).size())

print('Total no. of records = ', len(df))
print('No. of unique transactions = ', df['transaction_id'].nunique())
print('Rows with repeated transaction IDs = ', df['transaction_id'].duplicated().sum())
print('Exact duplicate rows = ', df.duplicated().sum())
df = df.drop_duplicates()

print(df['reg_type_en'].nunique())
print(df['property_sub_type_en'].nunique())


numeric_cols = df.select_dtypes(include='number').columns
print(df[numeric_cols].lt(0).sum())

calculated_price = df.loc[:,'actual_worth']/df.loc[:,'procedure_area']
price_match = np.isclose(
    calculated_price,
    df['meter_sale_price'],
    rtol=1e-5,
    atol=0.01)
print(price_match.mean())

df = df.dropna(subset=['instance_date'])
df = df[df['trans_group_en']=='Sales']
print(df[['procedure_name_en', 'reg_type_en']].value_counts())

df = df[(df['actual_worth'] > 0) & (df['procedure_area'] > 0)]

df['price_per_sqm'] = df.loc[:,'actual_worth']/df.loc[:,'procedure_area']
pd.set_option('display.width', 200)
pd.set_option('display.max_columns', None)
print(df.groupby('procedure_name_en')['price_per_sqm'].describe())
print(df.groupby('property_type_en')['price_per_sqm'].describe())

df.groupby('procedure_name_en')['price_per_sqm'].describe()[['count', '25%', '50%', '75%']].round(0)
print(df.shape)
df = df[df['property_type_en'].isin(['Unit', 'Villa'])]
print(df.shape)
print(df['price_per_sqm'].max())

df=df[df['procedure_name_en'].isin(['Sell - Pre registration', 'Sell', 'Delayed Sell'])]
print(df.shape)
print(df['actual_worth'].sort_values(ascending=False).head(10))
print(df['actual_worth'].sort_values(ascending=False).tail(10))

print(df['procedure_area'].sort_values(ascending=False).head(10))
print(df['procedure_area'].sort_values(ascending=False).tail(10))

print(df.groupby('property_type_en')['price_per_sqm'].quantile([0.001, 0.01, 0.5, 0.99, 0.999]))

df['area'] = df['master_project_en'].fillna(df['area_name_en'])
print('distinct areas:', df['area'].nunique(), '| missing:', df['area'].isna().sum())

cols = ['actual_worth', 'procedure_area', 'price_per_sqm', 'procedure_name_en', 'property_type_en', 'area']
ranked = df.sort_values('price_per_sqm', ascending=False)
print(ranked[cols].head(10))
print(ranked[cols].tail(10))


print('Before outlier rules: ', df.shape)

df = df[df['actual_worth']>=50000]
df = df[10<=df['procedure_area']]
df = df[df['procedure_area']<=5000]
print(df.shape)

parts = []
for name, i in df.groupby('property_type_en'):
    low, high= i['price_per_sqm'].quantile([0.01, 0.99])
    parts.append(i[i['price_per_sqm'].between(low, high)])
df = pd.concat(parts).copy()
print ('1-99 percentile trim: ', df.shape)

df['year'] = df['instance_date'].dt.year
df['month'] = df['instance_date'].dt.month
df['day'] = df['instance_date'].dt.day
df['is_offplan'] = df['reg_type_en']=='Off-Plan Properties'
print(df['is_offplan'].value_counts())

df = df.drop(columns=["meter_rent_price", "rent_value", "load_timestamp", "data_raw",
                      "procedure_id", "property_type_id", "reg_type_id",
                      "trans_group_id", "property_sub_type_id"])

df.to_csv("data/clean/transactions_clean.csv", index=False)
print("saved: ", df.shape)
