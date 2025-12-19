from dash import html, dcc
from django_plotly_dash import DjangoDash
import pandas as pd
import plotly.express as px

# Dash app
app = DjangoDash('CreditsDash')  # унікальна назва для Django

# Дані
data = pd.DataFrame([
    {'term':1,'credits':24},
    {'term':1,'credits':30},
    {'term':2,'credits':28},
    {'term':3,'credits':32}
])
agg = data.groupby('term')['credits'].agg(['min','mean','max']).reset_index()

# Layout
app.layout = html.Div([
    dcc.Dropdown(
        id='term-dropdown',
        options=[{'label': t, 'value': t} for t in agg['term']],
        value=agg['term'].iloc[0]
    ),
    dcc.Graph(id='credits-graph')
])

# Callback
from dash import Input, Output
@app.callback(
    Output('credits-graph','figure'),
    Input('term-dropdown','value')
)
def update_graph(selected_term):
    filtered = agg[agg['term'] == selected_term]
    fig = px.line(filtered, x=['min','mean','max'], y=filtered[['min','mean','max']].values[0],
                  labels={'x':'Metric','y':'Credits'}, title=f'Term {selected_term}')
    return fig
