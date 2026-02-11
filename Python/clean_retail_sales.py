import pandas as pd
import numpy as np

#importing the raw kaggle csv file

raw_data = "retail_sales_dataset.csv"
df = pd.read_csv(raw_data)

#Now that we have the data, let's try and understand the same

print("Original Shape: ", df.shape)
print(df.head())
print(df.info())

#Now that we know how our data looks like let's standardise the column names

df.columns = (

    df.columns 
    .str.strip()
    .str.lower()
    .str.replace(" ","_")
)

#Let's remove duplicate rows
df = df.drop_duplicates()
print("Shape after dropping duplicates", df.shape)
