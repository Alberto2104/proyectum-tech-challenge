import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
import pandas as pd

"""
    Graficar Facturación total por mes (DATA - DB SQLite)
"""
# Crear motor de conexión
ruta_db = 'DATA/DB/ventas.db'
engine = create_engine(f'sqlite:///{ruta_db}')

# Leer la tabla
facturacion_mensual = pd.read_sql_table('facturacion_mensual', con=engine)

# Mostrar los datos
print(facturacion_mensual)

# Graficar
plt.figure(figsize=(10, 5))
plt.plot(facturacion_mensual['mes'], facturacion_mensual['total'], marker='o', color='teal')
plt.title('Facturación total por mes')
plt.xlabel('Mes')
plt.ylabel('Total facturado')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig('IMG/grafico-matplotlib.png')
plt.close()
# Mostrar en pantalla
# plt.show()

sns.set(style='whitegrid')
sns.lineplot(data=facturacion_mensual, x='mes', y='total', marker='o')
plt.title('Facturación total por mes')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('IMG/grafico-seaborn.png')

# Mostrar en pantalla
plt.show()

plt.close()

