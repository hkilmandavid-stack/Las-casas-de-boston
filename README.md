
# Las casas de Boston

Este proyecto explora el famoso dataset de las casas de Boston, un conjunto de datos clásico en el ámbito del análisis de datos y la ciencia de datos. El dataset contiene información sobre diferentes características de viviendas en Boston y su precio medio, lo que permite realizar diversos análisis estadísticos y de machine learning.

## Introducción

El dataset de las casas de Boston es ampliamente utilizado para:

- Analizar la relación entre las características de las viviendas (como número de habitaciones, antigüedad, distancia a centros de trabajo, etc.) y el precio de las mismas.
- Construir modelos de regresión para predecir el valor de una casa en función de sus atributos.
- Identificar variables que más influyen en el precio de las viviendas.
- Visualizar la distribución de precios y características en diferentes zonas de Boston.
- Detectar posibles outliers o valores atípicos en los datos.
- Evaluar el impacto de factores socioeconómicos y ambientales en el mercado inmobiliario.

Este análisis es útil tanto para fines educativos como para la práctica de técnicas de análisis exploratorio de datos, visualización y modelado predictivo.

## Ejemplo de visualización con Streamlit

El archivo `app_streamlit.py` es una aplicación sencilla creada con Streamlit para visualizar y explorar datos de las casas de Boston. A continuación se explica cada parte del código:

1. **Importación de librerías**:
	- `streamlit`, `pandas`, `numpy` y `matplotlib.pyplot` se utilizan para crear la interfaz, manipular datos y graficar.

2. **Título y descripción**:
	- Se muestra un título y una breve descripción en la app.

3. **Generación de datos simulados**:
	- Se crea un DataFrame con datos aleatorios de precio, número de habitaciones y antigüedad. Esto es solo un ejemplo; puedes reemplazarlo por el dataset real.

4. **Visualización de las primeras filas**:
	- Se muestran las primeras filas del DataFrame para dar una vista rápida de los datos.

5. **Histograma de precios**:
	- Se genera un histograma usando matplotlib para visualizar la distribución de los precios de las casas.

6. **Gráfico de dispersión habitaciones vs precio**:
	- Se muestra una gráfica de dispersión para analizar la relación entre el número de habitaciones y el precio de las casas.

Para ejecutar la aplicación, usa el siguiente comando:

```bash
streamlit run app_streamlit.py
```

Puedes modificar el archivo para cargar el dataset real y personalizar los análisis y visualizaciones según tus necesidades.

## Visualización geoespacial

La visualización geoespacial permite analizar la distribución de las casas en el espacio geográfico de Boston. Utilizando coordenadas (latitud y longitud) asociadas a cada vivienda, es posible representar los datos sobre un mapa para identificar patrones espaciales, zonas con precios elevados o bajos, y la influencia de la ubicación en el valor de las propiedades.

Algunos ejemplos de análisis geoespacial que se pueden realizar con el dataset de las casas de Boston:

- Mapear la ubicación de cada casa sobre un mapa interactivo.
- Visualizar la concentración de viviendas en diferentes barrios o distritos.
- Analizar cómo varía el precio medio de las casas según la zona geográfica.
- Detectar agrupaciones (clusters) de viviendas con características similares.

En Streamlit, se pueden utilizar funciones como `st.map()` o librerías externas como `folium` o `pydeck` para crear mapas interactivos y enriquecer el análisis visual del dataset.
