import os
import pickle
import numpy as np
import pandas as pd
import faiss
import pickle
from tqdm import tqdm
import  pandas as pd
import sqlite3
from sentence_transformers import SentenceTransformer


conn        = sqlite3.connect("ecommerce.db")
print("Data connected sucessfully")
customers   = pd.read_csv("customers_dataset.csv")
geolocation = pd.read_csv("geolocation_dataset.csv")
items       = pd.read_csv("order_items_dataset.csv")
payments    = pd.read_csv("order_payments_dataset.csv")
reviews     = pd.read_csv("order_reviews_dataset.csv")
orders      = pd.read_csv("orders_dataset.csv")
products    = pd.read_csv("products_dataset.csv")
sellers     = pd.read_csv("sellers_dataset.csv")

#cleaning the null value in reviews
reviews=reviews.dropna(subset=("review_comment_message"))
print("successfuly droped null values")
# Save to DB
customers.to_sql("customers", conn, if_exists="replace", index=False)
geolocation.to_sql("geolocation", conn, if_exists="replace", index=False)
items.to_sql("order_items", conn, if_exists="replace", index=False)
payments.to_sql("payments", conn, if_exists="replace", index=False)
reviews.to_sql("reviews", conn, if_exists="replace", index=False)
orders.to_sql("orders", conn, if_exists="replace", index=False)
products.to_sql("products", conn, if_exists="replace", index=False)
sellers.to_sql("sellers", conn, if_exists="replace", index=False)

conn.close()

print("Database created successfully!")
print(customers.head())
print(geolocation.isnull().sum())
print(items.isnull().sum())
print(payments.isnull().sum())
print(reviews.isnull().sum())
print(orders.isnull().sum())
print(products.isnull().sum())
print(sellers.isnull().sum())



#merge 8 tables
def load_merged_data(db_path="ecommerce.db"):
    import sqlite3
    conn = sqlite3.connect(db_path)

    query = """
    SELECT *
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    JOIN sellers s ON oi.seller_id = s.seller_id
    JOIN payments pay ON o.order_id = pay.order_id
    JOIN reviews r ON o.order_id = r.order_id
    """

    df = pd.read_sql(query, conn)
    conn.close()

    print(f"✅ Merged data: {len(df)} rows")

    return df
df = load_merged_data()

print("Rows:", len(df))
print("Columns:", df.columns.tolist())

#cleaning
def clean_and_prepare(df):
    df = df.dropna(subset=["review_comment_message"])

    df["review_comment_message"] = df["review_comment_message"].str.lower()
    df = df.drop_duplicates()
    print(df.duplicated().sum())
    # Convert row → text
    df["combined_text"] = (
        "orders " + df["order_id"].astype(str) +
        " products " + df["product_id"].astype(str) +
        " review score " + df["review_score"].astype(str) +
        " reviews " + df["review_comment_message"]
    )

    print("✅ Text prepared")

    return df

if __name__ == "__main__":
    print("🚀 Running file")

    # test data
    import pandas as pd

    df = pd.DataFrame({
        "order_id": [1, 2],
        "product_id": [101, 102],
        "review_score": [5, 3],
        "review_comment_message": ["Good product", "Late delivery"]
    })

    df = clean_and_prepare(df)
