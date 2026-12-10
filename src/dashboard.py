import plotly.graph_objects as go
from dash import Dash, dcc, html

from main import build_market_snapshot

SERIES = ("instrument", "benchmark")


def comparison_figure(snapshot):
    chart = go.Figure()
    for role, color in zip(SERIES, ("#0b766f", "#6252a3"), strict=True):
        values = snapshot[f"{role}_base_100"]
        chart.add_scatter(
            x=[row["date"] for row in values],
            y=[row["value"] for row in values],
            name=snapshot[role]["ticker"],
            mode="lines",
            line={"color": color, "width": 3},
        )
    chart.update_layout(
        template="plotly_white",
        title="Instrument vs Benchmark",
        xaxis_title="Date",
        yaxis_title="Base 100",
        hovermode="x unified",
    )
    return chart


def performance_card(title, value):
    return html.Div(
        [html.Div(title), html.Strong(value, style={"fontSize": "1.5rem"})],
        style={"padding": "1rem", "background": "#f0f4f8", "borderRadius": "0.5rem"},
    )


def create_app():
    snapshot = build_market_snapshot()
    app = Dash(__name__, title="MarketPulse")
    asset_labels = [f"{snapshot[role]['ticker']} · {snapshot[role]['name']}" for role in SERIES]
    app.layout = html.Main(
        [
            html.H1("MarketPulse"),
            html.P(snapshot["provider"]),
            html.Dl(
                [
                    html.Dt("Instrument"),
                    html.Dd(asset_labels[0]),
                    html.Dt("Benchmark"),
                    html.Dd(asset_labels[1]),
                    html.Dt("Lookback"),
                    html.Dd(snapshot["lookback"]),
                    html.Dt("Interval"),
                    html.Dd(snapshot["interval"]),
                ]
            ),
            html.Div(
                [
                    performance_card("Instrument return", f"{snapshot['instrument_return']:+.2f}%"),
                    performance_card("Benchmark return", f"{snapshot['benchmark_return']:+.2f}%"),
                    performance_card(
                        "Relative performance", f"{snapshot['relative_performance']:+.2f} pts"
                    ),
                ],
                style={
                    "display": "grid",
                    "gridTemplateColumns": "repeat(auto-fit, minmax(160px, 1fr))",
                    "gap": "0.75rem",
                },
            ),
            dcc.Graph(figure=comparison_figure(snapshot), config={"displaylogo": False}),
        ],
        style={
            "maxWidth": "64rem",
            "margin": "2rem auto",
            "padding": "0 1rem",
            "color": "#182838",
            "fontFamily": "system-ui, sans-serif",
        },
    )
    return app


if __name__ == "__main__":
    create_app().run(debug=False)
