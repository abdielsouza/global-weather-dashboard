from scripts.processor import DataProcessor
from dash import Dash, dcc, html
import plotly.express as px
import plotly.io as pio
import dash
import polars as pl

class Dashboard:
    def __init__(self):
        self._processor = DataProcessor()
        self._app = Dash(__name__, assets_folder="../assets")

    def _update_map(self, metric):
        df_grouped_by_country = self._processor.dataset.group_by("country").agg(**{
            "temperature_celsius": pl.col("temperature_celsius").mean(),
            "precip_mm": pl.col("precip_mm").sum(),
            "humidity": pl.col("humidity").mean(),
        }).to_pandas().reset_index()

        fig = px.choropleth(
            df_grouped_by_country,
            locations="country",
            locationmode="country names",
            color=metric,
            color_continuous_scale="Viridis",
            title=f"Mapa Climático Global - {metric.replace('_', ' ').title()}",
        )
        return fig

    def prepare_all(self):
        self._processor.process_data()

        pio.templates.default = "plotly_dark"

        kpis = {
            "avg_temp": self._processor.dataset["temperature_celsius"].mean(),
            "max_temp": self._processor.dataset["temperature_celsius"].max(),
            "min_temp": self._processor.dataset["temperature_celsius"].min(),
            "total_precip": self._processor.dataset["precip_mm"].sum(),
        }

        self._app.layout = html.Div([
            # The header div
            html.Div([
                html.H1("Weather Dashboard"),
            ], id="header-div"),

            html.Br(),
            
            # KPI Cards
            html.Div([
                html.Div([
                    html.H1("Temperatura média global"),
                    html.P(f"{kpis["avg_temp"]:.2f} °C".replace(".", ",")),
                ], className="kpi-card"),
                html.Div([
                    html.H1("Máxima registrada"),
                    html.P(f"{kpis["max_temp"]:.2f} °C".replace(".", ",")),
                ], className="kpi-card"),
                html.Div([
                    html.H1("Mínima registrada"),
                    html.P(f"{kpis["min_temp"]:.2f} °C".replace(".", ",")),
                ], className="kpi-card"),
                html.Div([
                    html.H1("Total de chuva"),
                    html.P(f"{kpis["total_precip"]:.2f} mm".replace(".", ",")),
                ], className="kpi-card"),
            ], id="kpi-cards"),

            html.Br(),

            # Global map (choropleth)
            html.Div([
                html.H2("Mapa Climático Global"),
                dcc.Dropdown(
                    id="metric-dropdown",
                    options=[
                        {"label": "Temperatura Média (°C)", "value": "temperature_celsius"},
                        {"label": "Precipitação Total (mm)", "value": "precip_mm"},
                        {"label": "Umidade Média (%)", "value": "humidity"},
                    ],
                    value="temperature_celsius",
                    clearable=False,
                    className="Select-control"
                ),
                dcc.Graph(id="choropleth-map"),
            ], id="map-section"),
        ])

        self._app.callback(
            dash.dependencies.Output("choropleth-map", "figure"),
            [dash.dependencies.Input("metric-dropdown", "value")]
        )(lambda metric: self._update_map(metric))

    def render(self):
        self._app.run(debug=True)

    @property
    def app(self):
        return self._app