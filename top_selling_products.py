from sqlalchemy import create_engine
import pandas as pd


# Crear motor de conexión
ruta_db = 'DATA/DB/ventas.db'
engine = create_engine(f'sqlite:///{ruta_db}')

# Leer la tabla
df_venta_producto = pd.read_sql_table('venta_producto', con=engine)

# Mostrar los datos
#print(df_venta_producto)
# Top N
producto_top_n = df_venta_producto.nlargest(3, 'cantidad')
print("Productos más vendido por cantidad top (3):")
print(producto_top_n)