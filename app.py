#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import streamlit as st
import pandas as pd
import requests
from io import BytesIO
import plotly.express as px

# --- Carga de datos desde INDEC ---
url = "http://www.indec.gob.ar/ftp/cuadros/economia/sh_emae_actividad_base2004.xls"
r = requests.get(url)
df = pd.read_excel(BytesIO(r.content), engine="xlrd", header=None)
df = df.iloc[4:-2].reset_index(drop=True)
df[0] = df[0].ffill()
df[1] = df[1] + " " + df[0].astype(str)

# --- Gráfico Plotly ---
data = pd.DataFrame({"Fecha": df[1], "Índice": df[6]})
fig = px.line(
    data, x="Fecha", y="Índice",
    title="Estimador Mensual de Actividad Económica (INDEC)",
    template="plotly_white"
)
fig.update_traces(line=dict(width=4, color="#0078D4"))

# --- Interfaz Streamlit ---
st.title("📈 Gráfico INDEC - EMAE")
st.plotly_chart(fig, use_container_width=True)

