import plotly.express as px

def interactive_plot(df):
    fig = px.box(
        df,
        x="Patient Type",
        y="Total_Visit_Time_Min",
        title="Interactive Visit Duration Analysis"
    )
    fig.show()
