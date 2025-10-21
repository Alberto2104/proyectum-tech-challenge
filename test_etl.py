import pandas as pd
from pipeline_etl import transform

def test_calculo_total():
    # Datos de prueba
    data = {
        'producto': ['A', 'B'],
        'cantidad': [2, 5],
        'precio_unitario': [10.0, 3.5],
        'fecha': ['2025-10-01', '2025-10-02']
    }
    df_test = pd.DataFrame(data)

    # Aplicar transformación
    df_resultado = transform(df_test)

    print(df_resultado)

    # Verificar columna 'total'
    expected_total = [20.0, 17.5]
    assert df_resultado['total'].tolist() == expected_total, "La columna 'total' no fue calculada correctamente"