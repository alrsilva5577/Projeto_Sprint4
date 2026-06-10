import streamlit as st
import pandas as pd
import plotly.express as px

st.header("Aplicativo do Projeto Sprint 4")

try:
    car_data = pd.read_csv('datasets/vehicles_us.csv')
except Exception:
    car_data = pd.read_csv('vehicles_us.csv')

# Título do aplicativo
st.title("Painel de Análise de Vendas de Carros 🚗")

# --- BOTÃO 1: HISTOGRAMA ---
hist_button = st.button('Criar histograma') # criar um botão
        
if hist_button: # se o botão for clicado
    # escrever uma mensagem
    st.write('Criando um histograma para o conjunto de dados de anúncios de vendas de carros')
            
    # criar um histograma
    fig = px.histogram(car_data, x="odometer")
        
        # exibir um gráfico Plotly interativo
    st.plotly_chart(fig, use_container_width=True)

# --- BOTÃO 2: GRÁFICO DE DISPERSÃO ---
scatter_button = st.button('Criar gráfico de dispersão') # criar o novo botão

if scatter_button: # se o segundo botão for clicado
    # escrever uma mensagem informativa
    st.write('Criando um gráfico de dispersão relacionando Preço e Quilometragem')
    
    # criar um gráfico de dispersão (Preço vs. Odômetro)
    # color="condition" adiciona cores diferentes para cada condição do carro (excelente, bom, etc)
    fig_scatter = px.scatter(
        car_data, 
        x="odometer", 
        y="price", 
        color="condition",
        title="Relação entre Quilometragem e Preço por Condição do Veículo"
    )

    # exibir o gráfico Plotly interativo na tela
    st.plotly_chart(fig_scatter, use_container_width=True)