import plotly.express as px
import pandas as pd


def generate_chart(df):

    # Empty dataframe
    if df.empty:
        return None

    # Minimum 2 columns needed
    if len(df.columns) ==2 and len(df)==1:
        df =pd.DataFrame({"category":df.columns,"value":df.loc[0].values})
        return None

    # Detect columns
    numeric_cols = df.select_dtypes(
        include=['int64', 'float64']
    ).columns.tolist()

    categorical_cols = df.select_dtypes(
        include=['object']
    ).columns.tolist()

    chart = None

    # ================= PIE CHART ================= #
    # Small category distributions
    if len(categorical_cols) >= 1 and len(numeric_cols) >= 1 and len(df) <= 5:

        chart = px.pie(
            df,
            names="category",
            values="value",
            title=f"Distribution"
        )

    # ================= BAR CHART ================= #
    elif len(categorical_cols) >= 1 and len(numeric_cols) >= 1:

        chart = px.bar(
            df,
            x="category",
            y="value",
            title=f"Comparison"
        )

    # ================= LINE CHART ================= #
    elif len(numeric_cols) >= 2:

        chart = px.line(
            df,
            x=numeric_cols[0],
            y=numeric_cols[1],
            title=f"{numeric_cols[1]} vs {numeric_cols[0]}"
        )

    # ================= SINGLE NUMERIC COLUMN ================= #
    elif len(numeric_cols) == 1:

        chart = px.bar(
            df,
            y=numeric_cols[0],
            title=numeric_cols[0]
        )

    return chart