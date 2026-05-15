from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def generate_sql(query):

    prompt = f"""
You are an expert SQLite SQL generator for an E-Commerce Analytics System.

Generate ONLY valid SQLite SQL query.

Do NOT include:
- markdown
- ```sql
- explanations
- comments

Database Schema:

Table customers:
- customer_id
- customer_city
- customer_state

Table orders:
- order_id
- customer_id
- order_status
- order_purchase_timestamp

Table order_items:
- order_id
- product_id
- seller_id
- price
- freight_value

Table products:
- product_id
- product_category_name

Table sellers:
- seller_id
- seller_city
- seller_state

Table order_payments:
- order_id
- payment_type
- payment_value

Table order_reviews:
- review_id
- order_id
- review_score
- review_comment_message

Rules:
1. Use SQLite syntax only
2. Never create fake columns
3. Product sales come from order_items table
4. Revenue comes from order_payments.payment_value
5. Reviews come from order_reviews
6. Use COUNT(*) for totals
7. Use LIMIT 10 for top queries
8. Use proper JOINS where needed
9. order status comes from orders.order_status
10. product sales come from order_items
11. revenue comes from order_payments.payment_value
12. complaints mean review_score <= 2
13. positive reviews mean review_score >= 4



Question:
{query}
"""

    response = client.chat.completions.create(
        model="meta-llama/llama-3-8b-instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    sql_query = response.choices[0].message.content.strip()

    return sql_query