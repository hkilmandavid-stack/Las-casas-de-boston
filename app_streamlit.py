import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title('Visualización de datos: Casas de Boston')

st.write('Este es un ejemplo básico de visualización de datos usando Streamlit, pandas y matplotlib.')

# Ejemplo de datos simulados (puedes reemplazar por el dataset real)
data = {
    'Precio': np.random.randint(200000, 600000, 100),
    'Habitaciones': np.random.randint(3, 8, 100),
    'Antigüedad': np.random.randint(1, 50, 100)
}
df = pd.DataFrame(data)

st.subheader('Primeras filas del dataset')
st.dataframe(df.head())

st.subheader('Histograma de precios')
fig, ax = plt.subplots()
ax.hist(df['Precio'], bins=20, color='skyblue', edgecolor='black')
ax.set_xlabel('Precio')
ax.set_ylabel('Cantidad de casas')
st.pyplot(fig)

st.subheader('Relación entre habitaciones y precio')
st.scatter_chart(df, x='Habitaciones', y='Precio')
