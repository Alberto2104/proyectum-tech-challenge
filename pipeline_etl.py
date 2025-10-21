import pandas as pd
from sqlalchemy import create_engine

# ─────────────────────────────────────────────
# ETL: Extracción, Transformación y Carga
# ─────────────────────────────────────────────

# EXTRACT: Cargar datos desde archivo CSV

def extract_csv(path):
    """Extrae los datos desde un archivo CSV."""

    print("Datos cargados desde CSV") 

    return pd.read_csv(path)



# TRANSFORM: Limpiar y preparar los datos

def transform(df):
    """Transforma y limpia los datos."""
    
    # Análisis exploratorio completo
    #print("Vista general del DataFrame original:")
    #print(df)

    # Verificar filas con al menos un valor nulo
    df_nulos = df[df.isnull().any(axis=1)]

    # Verificar filas con valores inconsistentes (cantidad o precio negativo)
    df_eliminados = df[(df['cantidad'] < 0) | (df['precio_unitario'] < 0)]

    # Mostrar los datos que serán eliminados
    print("\n Filas con valores nulos:")
    print(df_nulos)

    print("\n Filas con cantidad o precio negativo:")
    print(df_eliminados)

    # Limpieza de datos
    # Eliminar nulos en columnas clave
    df = df.dropna(subset=['producto', 'cantidad', 'precio_unitario', 'fecha'])

    # Filtrar por condiciones lógicas válidas
    df = df[(df['cantidad'] >= 0) & (df['precio_unitario'] >= 0)]

    # Mostrar DataFrame limpio
    #print("\n DataFrame limpio y validado:")
    #print(df)

    # Columna 'total' como cantidad * precio_unitario
    df['total'] = df['cantidad'] * df['precio_unitario']

    # Mostrar las primeras filas con la nueva columna
    print("DataFrame con columna 'total' generada:")
    print(df.head())

    return df



# LOAD: Guardar en base de datos SQLite

def load_to_sqlite(df, db_path, table_name):
    """Persistir los datos transformados/análisis a una base de datos SQLite."""
    # Crear conexión a SQLite (archivo local)
    engine = create_engine(f'sqlite:///{db_path}')

    # Guardar DataFrame en tablas
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)
    
    print(f'{table_name} guardada en la DB SQLite: ventas.db')     


# ─────────────────────────────────────────────
# BLOQUE PRINCIPAL DE EJECUCIÓN
# ─────────────────────────────────────────────

if __name__ == '__main__':
    # Parámetros
    ruta_csv = 'DATA/ventas.csv'
    ruta_db = 'DATA/DB/ventas.db'
    tabla_destino = 'ventas'

    # Ejecución del proceso ETL
    
    # Extract
    df_raw = extract_csv(ruta_csv)

    # Visualización inicial
    print("Primeras filas del DataFrame:")
    print(df_raw.head(4))
    print(f"Dimensiones del DataFrame (filas, columnas): {df_raw.shape}")
    
    # Transform
    df_total = transform(df_raw)

    # Data Analysis
    """ Análisis básico
    a) El producto más vendido por cantidad.
    b) El producto con mayor facturación total.
    c) La facturación total por mes.
    """

    ###############################################
    # El producto más vendido por cantidad

    # Agrupar por producto y sumar la cantidad vendida
    ventas_por_producto = df_total.groupby('producto', sort=False)['cantidad'].sum().reset_index()
    print(ventas_por_producto)

    # Acceder a la fila con mayor cantidad sin ordenar todo
    producto_top = ventas_por_producto.loc[ventas_por_producto['cantidad'].idxmax()]

    # Mostrar el producto más vendido

    # Top 1
    print("Producto más vendido por cantidad:")
    print(producto_top)

    # Top N
    producto_top_n = ventas_por_producto.nlargest(3, 'cantidad')
    print("Productos más vendido por cantidad top (3):")
    print(producto_top_n)

    ###############################################
    # El producto con mayor facturación total

    # Agrupar por producto y sumar la facturación total
    #facturacion_por_producto = df_total.groupby('producto', sort=False)['total'].sum().reset_index()
    facturacion_por_producto = (
                                df_total
                                .groupby('producto', sort=False)
                                .agg({
                                    'total': 'sum',
                                    'cantidad': 'sum'
                                })
                                .reset_index()
                            )

    #print(facturacion_por_producto)
    # Obtener el producto con mayor facturación
    producto_top_facturacion = facturacion_por_producto.loc[facturacion_por_producto['total'].idxmax()]

    # Mostrar resultado
    print("Producto con mayor facturación total:")
    print(f"Producto: {producto_top_facturacion['producto']}")
    print(f"Facturación total: {producto_top_facturacion['total']:.2f}")


    ###############################################
    # Facturación total por mes    

    # Asegurar que la columna 'fecha' sea tipo datetime
    df_total['fecha'] = pd.to_datetime(df_total['fecha'])
    
    df_total['nombre_mes'] = df_total['fecha'].dt.month_name()

    # Extraer el mes en formato YYYY-MM
    df_total['mes'] = df_total['fecha'].dt.to_period('M').astype(str)
    #print(df_total.head())

    # Agrupar por mes y sumar la facturación
    df_facturacion_mensual = df_total.groupby(['mes', 'nombre_mes'], sort=False)['total'].sum().reset_index()\
                                .sort_values(by='mes')

    # Mostrar facturación total por mes
    print("Facturación total por mes:")
    print(df_facturacion_mensual)

    ###############################################


    # Load

    load_to_sqlite(df_total, ruta_db, 'venta_total')
    load_to_sqlite(facturacion_por_producto, ruta_db, 'venta_producto')
    load_to_sqlite(df_facturacion_mensual, ruta_db, 'facturacion_mensual')
    

    

    print("Proceso ETL completado con éxito.")


