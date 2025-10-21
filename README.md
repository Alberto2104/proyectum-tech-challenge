# proyectum-tech-challenge
Prueba técnica. Proyectum

# 📦 ETL de Ventas – Análisis y Visualización

Este proyecto realiza un flujo completo de **Extracción, Transformación y Carga (ETL)** sobre datos de ventas, seguido de análisis de productos más vendidos y generación de gráficos de facturación mensual.

---

## 🗂️ Estructura del proyecto

├── DATA/
│   ├── ventas.csv
│   └── DB/
│       └── ventas.db
├── pipeline_etl.py
├── top_selling_products.py
├── generate_chart.py
├── test_etl.py
├── README.md


---

## 🚀 Ejecución del ETL

El script `pipeline_etl.py` realiza:

- 📥 Extracción desde `DATA/ventas.csv`
- 🧹 Limpieza y validación de datos
- 🧮 Cálculo de facturación total
- 📊 Análisis de productos y facturación mensual
- 💾 Carga en base de datos SQLite (`ventas.db`)

### ▶️ Ejecutar:

bash
python pipeline_etl.py

Verificar de que el archivo ventas.csv esté en la carpeta DATA/.

🏆 Análisis de datos
Se muestra en consola los siguientes resultados

- El producto más vendido por cantidad.
- El producto con mayor facturación total.
- La facturación total por mes


🏆 Consultar productos más vendidos
El script top_selling_products.py permite consultar:

- El top 3 de productos por cantidad


bash
python top_selling_products.py


📊 Generar gráfico de facturación
El script generate_chart.py permite visualizar y guardar el grafico que representa la facturación mensual.

bash
python generate_chart.py
-El gráfico se basa en la tabla facturacion_mensual generada por el ETL.

🧪 Pruebas automatizadas
El archivo test_etl.py contiene pruebas con pytest para validar la lógica de transformación, incluyendo el cálculo de la columna 'total'.

Instalar dependencias (con pipenv)

bash
pipenv install --dev pytest
bash
pytest test_etl.py

📌 Requisitos
- Python 3.8 o superior
- pandas
- sqlalchemy
- matplotlib (para gráficos)
- seaborn (para gráficos)
- pytest (solo para pruebas)

Se recomienda el uso de entornos virtuales como pipenv o similares

📄 Consulta SQL – Productos más vendidos
El archivo query_top_selling_products.sql contiene una consulta SQL que permite obtener los 3 productos más vendidos por cantidad desde la tabla venta_producto en la base de datos SQLite.

▶️ Ejecutar
En DB Browser for SQLite o similar:
- Abre el archivo ventas.db.
- Ve a la pestaña "Execute SQL".
- Carga o pega el contenido del archivo .sql.
- Ejecuta la consulta para ver los resultados.


✍️ Autor
Alberto D.C. – Ingeniero de software y datos
Especializado en desarrollo backend, plataformas cloud, análisis de datos y visualización técnica.


