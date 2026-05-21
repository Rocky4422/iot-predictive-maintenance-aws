import dash
from dash import dcc, html
import plotly.graph_objs as go
import pandas as pd
from dash.dependencies import Input, Output

app = dash.Dash(__name__)

app.layout = html.Div(style={'backgroundColor': '#1a1a2e', 'minHeight': '100vh', 'padding': '20px'}, children=[
    html.H1('IoT Predictive Maintenance Dashboard',
            style={'color': '#00d4ff', 'textAlign': 'center', 'fontFamily': 'Arial'}),
    html.H3('Machine-001 | Real-time Monitoring',
            style={'color': '#888', 'textAlign': 'center', 'fontFamily': 'Arial'}),

    dcc.Interval(id='interval', interval=5000, n_intervals=0),

    html.Div(style={'display': 'flex', 'justifyContent': 'center', 'gap': '20px', 'margin': '20px'}, children=[
        html.Div(id='status-box', style={'padding': '20px', 'borderRadius': '10px',
                 'backgroundColor': '#16213e', 'color': 'white', 'textAlign': 'center',
                 'minWidth': '200px', 'fontFamily': 'Arial'}),
        html.Div(id='temp-box', style={'padding': '20px', 'borderRadius': '10px',
                 'backgroundColor': '#16213e', 'color': 'white', 'textAlign': 'center',
                 'minWidth': '200px', 'fontFamily': 'Arial'}),
        html.Div(id='vibration-box', style={'padding': '20px', 'borderRadius': '10px',
                 'backgroundColor': '#16213e', 'color': 'white', 'textAlign': 'center',
                 'minWidth': '200px', 'fontFamily': 'Arial'}),
    ]),

    dcc.Graph(id='temp-graph'),
    dcc.Graph(id='vibration-graph'),
])

@app.callback(
    [Output('temp-graph', 'figure'),
     Output('vibration-graph', 'figure'),
     Output('status-box', 'children'),
     Output('temp-box', 'children'),
     Output('vibration-box', 'children')],
    [Input('interval', 'n_intervals')]
)
def update(n):
    try:
        df = pd.read_csv('sensor_data.csv')
        df = df.tail(50)

        last = df.iloc[-1]
        status = last['status']
        temp = last['temperature']
        vib = last['vibration']

        color = '#00ff88' if status == 'NORMAL' else '#ffaa00' if status == 'WARNING' else '#ff4444'

        temp_fig = go.Figure()
        temp_fig.add_trace(go.Scatter(x=df['timestamp'], y=df['temperature'],
                           mode='lines+markers', name='Temperature',
                           line=dict(color='#ff6b6b', width=2)))
        temp_fig.add_hline(y=88, line_dash='dash', line_color='red', annotation_text='CRITICAL 88°C')
        temp_fig.add_hline(y=78, line_dash='dash', line_color='orange', annotation_text='WARNING 78°C')
        temp_fig.update_layout(title='Temperature Over Time (°C)',
                               paper_bgcolor='#16213e', plot_bgcolor='#16213e',
                               font=dict(color='white'), height=300)

        vib_fig = go.Figure()
        vib_fig.add_trace(go.Scatter(x=df['timestamp'], y=df['vibration'],
                          mode='lines+markers', name='Vibration',
                          line=dict(color='#00d4ff', width=2)))
        vib_fig.update_layout(title='Vibration Over Time (m/s²)',
                              paper_bgcolor='#16213e', plot_bgcolor='#16213e',
                              font=dict(color='white'), height=300)

        status_div = [html.H2(status, style={'color': color, 'margin': '0'}),
                      html.P('Machine Status', style={'color': '#888', 'margin': '5px 0 0 0'})]
        temp_div = [html.H2(f'{temp}°C', style={'color': '#ff6b6b', 'margin': '0'}),
                    html.P('Temperature', style={'color': '#888', 'margin': '5px 0 0 0'})]
        vib_div = [html.H2(f'{vib}', style={'color': '#00d4ff', 'margin': '0'}),
                   html.P('Vibration m/s²', style={'color': '#888', 'margin': '5px 0 0 0'})]

        return temp_fig, vib_fig, status_div, temp_div, vib_div
    except:
        return {}, {}, 'No data', 'No data', 'No data'

if __name__ == '__main__':
    app.run(debug=True, port=8050)
