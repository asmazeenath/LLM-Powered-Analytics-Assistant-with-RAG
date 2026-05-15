from fastapi import FastAPI
from pydantic import BaseModel

from llm.router import route_query
from rag.retriever import retrieve
from llm.synthesizer import generate_answer

from sql.nl_to_sql import generate_sql
from sql.engine import run_sql, clean_sql
from sql.chart_generator import generate_chart

app = FastAPI()


class Question(BaseModel):
    question: str


@app.post("/ask")
def ask_question(data: Question):

    query = data.question

    # STEP 1: Route Query
    route = route_query(query)

    # ================= SQL ROUTE ================= #
    if route == "SQL":

        sql_query = generate_sql(query)

        sql_query = clean_sql(sql_query)

        result_df = run_sql(sql_query)

        # Generate Chart
        chart = generate_chart(result_df)

        final_answer = generate_answer(
            query=query,
            results=str(result_df)
        )

        return {
            "route": "SQL",
            "sql": sql_query,
            "data": result_df.to_dict(orient="records"),
            "chart": chart.to_json() if chart else None,
            "answer": final_answer
        }

    # ================= RAG ROUTE ================= #
    elif route == "RAG":

        retrieved_chunks = retrieve(query)

        final_answer = generate_answer(
            query=query,
            results=retrieved_chunks
        )

        return {
            "route": "RAG",
            "results": retrieved_chunks,
            "answer": final_answer
        }

    # ================= HYBRID ROUTE ================= #
    else:

        sql_query = generate_sql(query)

        sql_query = clean_sql(sql_query)

        result_df = run_sql(sql_query)

        # Generate Chart
        chart = generate_chart(result_df)

        retrieved_chunks = retrieve(query)

        combined_context = f"""
SQL Results:
{str(result_df)}

Review Context:
{retrieved_chunks}
"""

        final_answer = generate_answer(
            query=query,
            results=combined_context
        )

        return {
            "route": "HYBRID",
            "sql": sql_query,
            "data": result_df.to_dict(orient="records"),
            "chart": chart.to_json() if chart else None,
            "rag_results": retrieved_chunks,
            "answer": final_answer
        }