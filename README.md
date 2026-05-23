# Análisis de eficiencia logística y riesgo de entregas tardías en una cadena de suministro

Proyecto académico de Data Science centrado en el dataset **DataCo SMART SUPPLY CHAIN**. El objetivo es analizar la eficiencia logística, el riesgo de entregas tardías y su relación con ventas, beneficio, regiones, categorías de producto y modos de envío.

El proyecto combina limpieza de datos, análisis exploratorio, creación de variables, visualizaciones e interpretación de resultados con un enfoque aplicado a operaciones y negocio.

---

## Dataset

El proyecto utiliza el dataset **DataCo SMART SUPPLY CHAIN for Big Data Analysis**, disponible en Kaggle:

https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis

Por tamaño, el archivo CSV original no se incluye en el repositorio. Para reproducir el proyecto, descarga el dataset desde Kaggle y coloca el archivo principal en la siguiente ruta:

```text
data/raw/DataCoSupplyChainDataset.csv
```

También se incluye el diccionario de variables en:

```text
docs/DescriptionDataCoSupplyChain.csv
```

El archivo procesado se genera automáticamente ejecutando:

```bash
python main.py
```

La salida se guarda en:

```text
data/processed/dataco_supply_chain_processed.csv
```

El dataset original contiene **180.519 filas y 53 columnas**, con información de pedidos, clientes, productos, ventas, descuentos, beneficios, regiones, fechas de pedido/envío, modos de envío y riesgo de entrega tardía.

---

## Preguntas de análisis

1. ¿Qué modos de envío concentran mayor riesgo de entrega tardía?
2. ¿Qué regiones o mercados presentan peor rendimiento logístico?
3. ¿Qué categorías de producto generan más ventas y beneficio?
4. ¿Existe relación entre descuentos, ventas, beneficio y retrasos?
5. ¿Qué patrones temporales aparecen en los pedidos?
6. ¿Qué variables parecen más relacionadas con el riesgo de entrega tardía?

---

## Estructura del repositorio

```text
supply-chain-late-delivery-eda/
├── data/
│   ├── raw/
│   │   └── .gitkeep
│   └── processed/
│       └── .gitkeep
├── docs/
│   └── DescriptionDataCoSupplyChain.csv
├── notebooks/
│   └── eda.ipynb
├── src/
│   ├── __init__.py
│   ├── cleaning.py
│   ├── config.py
│   ├── features.py
│   ├── io.py
│   ├── utils.py
│   └── viz.py
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
└── instrucciones.txt
```

---

## Tecnologías usadas

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

---

## Pipeline del proyecto

El proyecto sigue un flujo reproducible:

1. Carga del CSV original desde `data/raw/`.
2. Normalización de nombres de columnas a formato `snake_case`.
3. Revisión de calidad del dato: dimensiones, duplicados, nulos y tipos.
4. Conversión de fechas de pedido y envío a formato `datetime`.
5. Limpieza de cadenas de texto y revisión de tipos sospechosos.
6. Análisis de valores nulos y columnas con baja utilidad analítica.
7. Revisión de outliers plausibles mediante la regla IQR.
8. Creación de variables logísticas, temporales y financieras.
9. Análisis exploratorio univariado y bivariado.
10. Generación de visualizaciones con interpretación.
11. Exportación del dataset procesado a `data/processed/`.

---

## Principales transformaciones

- Normalización de columnas a minúsculas y formato `snake_case`.
- Conversión de `order_date` y `shipping_date` a tipo fecha.
- Revisión de duplicados exactos.
- Limpieza de espacios en columnas categóricas.
- Revisión de nulos en columnas como `Product Description` y `Order Zipcode`.
- Revisión de outliers en ventas, beneficios, descuentos, retrasos y margen.
- Conservación de outliers plausibles por representar posibles casos reales de negocio.
- Creación de nuevas variables:

| Variable | Descripción |
|---|---|
| `delivery_delay` | Diferencia entre días reales de envío y días planificados. |
| `is_late` | Indicador binario de entrega tardía. |
| `shipping_performance` | Clasificación del pedido como `early`, `on_time`, `late` o `canceled`. |
| `profit_margin` | Beneficio por pedido dividido entre ventas por cliente. |
| `order_year` | Año del pedido. |
| `order_month` | Mes del pedido. |
| `order_year_month` | Periodo mensual del pedido. |

---

## Principales resultados

- El dataset no presenta filas duplicadas exactas.
- Los valores nulos más relevantes aparecen en `Product Description`, completamente vacía, y `Order Zipcode`, con un porcentaje elevado de nulos.
- Aproximadamente el **54,83%** de los pedidos aparecen como entregas tardías.
- El modo de envío con mayor riesgo de retraso es `First Class`, con una tasa cercana al **95,32%**, seguido por `Second Class`, con aproximadamente **76,63%**.
- `Standard Class` presenta una tasa de retraso claramente menor, aunque concentra el mayor volumen de pedidos.
- La tasa de retraso por mercado se mantiene bastante estable, alrededor del **54-55%**, por lo que el mercado no parece explicar por sí solo el riesgo logístico.
- Las categorías `Fishing`, `Cleats`, `Camping & Hiking` y `Cardio Equipment` concentran una parte relevante de las ventas y el beneficio acumulado.
- Los descuentos no muestran una diferencia fuerte en la tasa de retraso por tramos, aunque los descuentos más altos se asocian con menor venta media y menor beneficio medio.
- La serie mensual muestra variaciones puntuales relevantes, como el aumento de pedidos en octubre de 2017, aunque no se interpreta causalmente por falta de información adicional.

---

## Visualizaciones incluidas

El notebook incluye visualizaciones orientadas a responder preguntas de negocio:

1. Distribución de entregas tardías frente a no tardías.
2. Riesgo de entrega tardía por modo de envío.
3. Categorías con mayor volumen de ventas.
4. Regiones con mayor beneficio acumulado.
5. Distribución del retraso de entrega.
6. Evolución mensual del volumen de pedidos.
7. Matriz de correlación entre variables numéricas seleccionadas.

Cada gráfico incluye título, ejes e interpretación en Markdown.

---

## Cómo ejecutar el proyecto

### 1. Clonar o descargar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd supply-chain-late-delivery-eda
```

También puedes descargar el proyecto como ZIP y descomprimirlo.

### 2. Crear entorno virtual

En Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

En macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Descargar el dataset

Descarga el dataset desde Kaggle:

https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis

Coloca el archivo principal en:

```text
data/raw/DataCoSupplyChainDataset.csv
```

### 5. Ejecutar el pipeline reproducible

```bash
python main.py
```

Esto generará:

```text
data/processed/dataco_supply_chain_processed.csv
```

### 6. Ejecutar el notebook

```bash
jupyter notebook notebooks/eda.ipynb
```

Dentro de Jupyter, ejecutar:

```text
Kernel > Restart & Run All
```

---

## Conclusiones

1. **El modo de envío es la variable operativa más relevante en este EDA.** `First Class` y `Second Class` presentan tasas de retraso muy superiores a `Standard Class`, lo que apunta a posibles diferencias en la planificación o cumplimiento de los plazos de servicio.

2. **La segmentación geográfica no explica por sí sola el riesgo de retraso.** Los mercados principales se mueven en tasas similares, alrededor del 54-55%, por lo que conviene priorizar el análisis operativo por modo de envío y condiciones logísticas.

3. **Las ventas y el beneficio se concentran en pocas categorías.** `Fishing`, `Cleats`, `Camping & Hiking` y `Cardio Equipment` destacan por su impacto comercial, por lo que son categorías prioritarias para estudiar capacidad, inventario y rendimiento operativo.

---

## Limitaciones y siguientes pasos

- La variable `late_delivery_risk` ya codifica el retraso, por lo que un modelo predictivo debería evitar variables que provoquen *data leakage*, como `delivery_delay`, si no están disponibles antes del envío.
- `Product Description` está vacía y `Order Zipcode` presenta muchos valores nulos, por lo que se documentan pero no se usan como variables prioritarias en las conclusiones.
- El dataset contiene identificadores, campos de cliente y variables no necesarias para un análisis público. Para publicar el proyecto conviene revisar qué columnas se muestran y evitar exponer información sensible o irrelevante.
- El análisis es exploratorio; no pretende demostrar causalidad, sino detectar patrones y señales que puedan orientar análisis posteriores.
- Como siguiente paso, sería recomendable construir un modelo simple de clasificación para estimar el riesgo de retraso usando solo variables conocidas en el momento del pedido.
- También sería útil incorporar información adicional sobre transportistas, costes logísticos, campañas comerciales, stock y SLA reales para explicar mejor las variaciones detectadas.

---

## Nota sobre archivos grandes

Los archivos CSV originales y procesados no se suben al repositorio para evitar archivos pesados. Están excluidos mediante `.gitignore`.

Para reproducir el proyecto:

1. Descargar el dataset desde Kaggle.
2. Colocar `DataCoSupplyChainDataset.csv` en `data/raw/`.
3. Ejecutar `python main.py`.
4. Abrir y ejecutar `notebooks/eda.ipynb`.

---