import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

engine = create_engine("postgresql://iot:123456@localhost:5432/iotdb")

def load(view):
    return pd.read_sql(f"SELECT * FROM {view}", engine)

st.title(" Dashboard IoT - Monitoramento de Temperatura")

st.header(" Média de temperatura por dispositivo")
df1 = load("avg_temp_por_dispositivo")
fig1 = px.bar(df1, x="device_id", y="avg_temp")
st.plotly_chart(fig1)

st.header(" Leituras por hora")
df2 = load("leituras_por_hora")
fig2 = px.line(df2, x="hora", y="contagem")
st.plotly_chart(fig2)

st.header(" Temperaturas máximas e mínimas por dia")
df3 = load("temp_max_min_por_dia")
fig3 = px.line(df3, x="data", y=["temp_max","temp_min"])
st.plotly_chart(fig3)