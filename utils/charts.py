import plotly.express as px


def fraud_distribution(df):

    fig = px.pie(
        df,
        names="Class",
        title="Fraud vs Genuine Transactions",
        hole=0.5,
        color="Class",
        color_discrete_map={
            0: "#2ECC71",
            1: "#E74C3C"
        }
    )

    return fig


def amount_histogram(df):

    fig = px.histogram(
        df,
        x="Amount",
        nbins=60,
        title="Transaction Amount Distribution"
    )

    return fig


def time_scatter(df):

    fig = px.scatter(
        df,
        x="Time",
        y="Amount",
        color="Class",
        title="Time vs Amount"
    )

    return fig
