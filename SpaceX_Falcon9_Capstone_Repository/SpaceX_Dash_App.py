import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

DATA_URL = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/dataset_part_2.csv"
try:
    df = pd.read_csv(DATA_URL)
except Exception:
    df = pd.read_csv("https://raw.githubusercontent.com/Abhigyan-RA/SpaceX-capstone/main/dataset_part_2.csv")

app = Dash(__name__)
sites = ["All Sites"] + sorted(df["LaunchSite"].dropna().unique().tolist())
app.layout = html.Div([
    html.H1("SpaceX Falcon 9 Landing Outcome Dashboard"),
    html.Label("Select launch site"),
    dcc.Dropdown(id="site-dropdown", options=[{"label":s,"value":s} for s in sites],
                 value="All Sites", clearable=False),
    dcc.Graph(id="success-pie"),
    dcc.Graph(id="payload-scatter"),
    dcc.Graph(id="site-success")
])

@app.callback(
    Output("success-pie","figure"),
    Output("payload-scatter","figure"),
    Output("site-success","figure"),
    Input("site-dropdown","value")
)
def update_dashboard(site):
    dff = df if site == "All Sites" else df[df["LaunchSite"] == site]
    pie = px.pie(dff, names="Class", title="Landing outcome distribution")
    scatter = px.scatter(dff, x="PayloadMass", y="FlightNumber", color="Class",
                         hover_data=["LaunchSite","Orbit"], title="Payload mass vs. flight number")
    grouped = dff.groupby("LaunchSite", as_index=False)["Class"].mean()
    bar = px.bar(grouped, x="LaunchSite", y="Class", title="Landing success rate by launch site",
                 labels={"Class":"Success rate"})
    return pie, scatter, bar

if __name__ == "__main__":
    app.run(debug=True)
