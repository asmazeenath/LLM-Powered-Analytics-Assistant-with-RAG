from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

import streamlit as st
import requests
import threading
import uvicorn
import plotly.io as pio

# ---------------- IMPORT YOUR MODULES ---------------- #

from llm.router import route_query
from rag.retriever import retrieve
from llm.synthesizer import generate_answer

from sql.nl_to_sql import generate_sql
from sql.engine import run_sql, clean_sql
from sql.chart_generator import generate_chart

# ---------------- FASTAPI BACKEND ---------------- #

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request Model
class Question(BaseModel):
    question: str

# Home Route
@app.get("/")
def home():
    return {"message": "API Working"}

# Main Ask Route
@app.post("/ask")
def ask_question(data: Question):

    query = data.question

    # STEP 1 → Route Query
    route = route_query(query)

    # ================= SQL ROUTE ================= #
    if route == "SQL":

        sql_query = generate_sql(query)

        sql_query = clean_sql(sql_query)

        result_df = run_sql(sql_query)

        # Generate chart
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

        # Generate chart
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

# ---------------- RUN FASTAPI ---------------- #

def run_fastapi():
    uvicorn.run(app, host="127.0.0.1", port=8000)

threading.Thread(target=run_fastapi, daemon=True).start()

# ---------------- STREAMLIT FRONTEND ---------------- #

st.set_page_config(page_title="RAG Analytics Assistant", layout="wide")

st.title("🤖 RAG Analytics Assistant")

question = st.text_input("Ask your question:")

# API Function
def get_answer(question):

    try:
        response = requests.post(
            "http://127.0.0.1:8000/ask",
            json={"question": question}
        )

        return response.json()

    except Exception as e:
        return {"answer": f"Error: {str(e)}"}

# Ask Button
if st.button("Ask"):

    if question:

        with st.spinner("Thinking..."):

            response = get_answer(question)

            # ---------------- DISPLAY ANSWER ---------------- #

            st.subheader("📌 Route")
            st.write(response.get("route"))

            st.subheader("🧠 Answer")
            st.write(response.get("answer"))

            # ---------------- SQL ---------------- #

            if response.get("sql"):

                st.subheader("🛢 Generated SQL")
                st.code(response.get("sql"), language="sql")

            # ---------------- DATAFRAME ---------------- #

            if response.get("data"):

                st.subheader("📊 Data")
                st.dataframe(response.get("data"))

            # ---------------- CHART ---------------- #

            if response.get("chart"):

                st.subheader("📈 Auto Generated Chart")

                fig = pio.from_json(response.get("chart"))

                st.plotly_chart(fig, use_container_width=True)

            # ---------------- RAG RESULTS ---------------- #

            if response.get("rag_results"):

                st.subheader("📚 Retrieved Reviews")

                for item in response.get("rag_results"):

                    st.write(item)