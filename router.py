def route_query(query: str):

    query = query.lower()

    sql_keywords = [
        "count",
        "total",
        "average",
        "sum",
        "highest",
        "lowest",
        "top",
        "customers",
        "orders",
        "sales",
        "price",
        "revenue",
        "products",
        "payment"
    ]

    rag_keywords = [
        "review",
        "feedback",
        "sentiment",
        "delivery experience",
        "customer opinion",
        "bad delivery",
        "good product",
        "bad",
        "good",
        "complaint",
        "experience",
        "delivery"
    ]

    # SQL Route
    if any(word in query for word in sql_keywords):
        return "SQL"

    # RAG Route
    elif any(word in query for word in rag_keywords):
        return "RAG"
    else:
        return "HYBRID"