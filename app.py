import pandas as pd
import streamlit as st
import plotly.graph_objects as go

PATH = "datasets/vehicles_us.csv"
df = pd.read_csv(PATH)

st.header('Aplicación Proyecto Sprint 7 para vehículos')

hist_checkbox = st.checkbox('Construir histograma')

# Lógica a ejecutar cuando se hace clic en el botón
if hist_checkbox:
    st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')

    # Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Histogram(x=df.odometer)])

    # Opcional: Puedes añadir un título al gráfico si lo deseas
    fig.update_layout(title_text='Distribución del Odómetro')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)

scatter_checkbox = st.checkbox('Construir Gráfico de dispersión')

# Lógica a ejecutar cuando se hace clic en el botón
if scatter_checkbox:
    st.write('Creación de un gráfico de dispersión para el conjunto de datos de anuncios de venta de coches')

    # Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Scatter(x=df.odometer, y=df.price, mode='markers')])

    # Opcional: Puedes añadir un título al gráfico si lo deseas
    fig.update_layout(title_text='Relación entre Odómetro y Precio')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)

bar_checkbox = st.checkbox('Construir Gráfico de Barras')

# Lógica a ejecutar cuando se hace clic en el botón
if bar_checkbox:
    st.write('Cantidad tipos de vehículos')
    
    r = df.groupby(df.type).type.size()
    
    r.index.name = "tipo"
    
    r = r.reset_index()
    
    r.rename(columns = {"type": "suma"}, inplace=True)
    
    fig = go.Figure(data=[go.Bar(x=r.tipo, y=r.suma)])

    fig.update_layout(title_text='Relación entre Odómetro y Precio')

    st.plotly_chart(fig, use_container_width=True)
