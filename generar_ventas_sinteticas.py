import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generar_datos_ventas(num_registros=1000):
    """
    Genera datos sintéticos de ventas con columnas: fecha, producto, cantidad, precio
    
    Args:
        num_registros: Número de registros a generar
    
    Returns:
        DataFrame con los datos de ventas
    """
    
    # Productos disponibles
    productos = [
        'Laptop Dell', 'Mouse Inalámbrico', 'Teclado Mecánico', 'Monitor Samsung',
        'Impresora HP', 'Webcam Logitech', 'Auriculares Sony', 'Disco Duro Externo',
        'Pendrive USB', 'Mousepad RGB', 'Silla Gamer', 'Escritorio Escandinavo',
        'Lámpara LED', 'Ventilador USB', 'Cargador Inalámbrico', 'Power Bank',
        'Base Notebook', 'Funda Laptop', 'Hub USB-C', 'Adaptador HDMI'
    ]
    
    # Precios base para cada producto (en euros)
    precios_base = {
        'Laptop Dell': 899.99,
        'Mouse Inalámbrico': 24.99,
        'Teclado Mecánico': 89.99,
        'Monitor Samsung': 249.99,
        'Impresora HP': 129.99,
        'Webcam Logitech': 79.99,
        'Auriculares Sony': 149.99,
        'Disco Duro Externo': 89.99,
        'Pendrive USB': 12.99,
        'Mousepad RGB': 29.99,
        'Silla Gamer': 299.99,
        'Escritorio Escandinavo': 199.99,
        'Lámpara LED': 34.99,
        'Ventilador USB': 19.99,
        'Cargador Inalámbrico': 24.99,
        'Power Bank': 39.99,
        'Base Notebook': 49.99,
        'Funda Laptop': 34.99,
        'Hub USB-C': 59.99,
        'Adaptador HDMI': 14.99
    }
    
    # Generar fechas aleatorias (últimos 12 meses)
    fecha_inicio = datetime.now() - timedelta(days=365)
    fechas = [fecha_inicio + timedelta(days=random.randint(0, 365)) for _ in range(num_registros)]
    fechas = [fecha.strftime('%Y-%m-%d') for fecha in fechas]
    
    # Generar datos
    datos = []
    for i in range(num_registros):
        producto = random.choice(productos)
        
        # Cantidad (1-5 unidades generalmente, ocasionalmente más)
        if random.random() < 0.85:  # 85% de probabilidad
            cantidad = random.randint(1, 3)
        else:
            cantidad = random.randint(4, 10)
        
        # Precio con variación del ±15%
        precio_base = precios_base[producto]
        variacion = random.uniform(-0.15, 0.15)
        precio = round(precio_base * (1 + variacion), 2)
        
        datos.append({
            'fecha': fechas[i],
            'producto': producto,
            'cantidad': cantidad,
            'precio': precio
        })
    
    df = pd.DataFrame(datos)
    
    # Ordenar por fecha
    df['fecha'] = pd.to_datetime(df['fecha'])
    df = df.sort_values('fecha').reset_index(drop=True)
    
    return df

if __name__ == "__main__":
    # Generar dataset
    print("Generando datos sintéticos de ventas...")
    df_ventas = generar_datos_ventas(num_registros=1000)
    
    # Guardar en CSV
    archivo_csv = 'datos_ventas.csv'
    df_ventas.to_csv(archivo_csv, index=False, encoding='utf-8-sig')
    print(f"Dataset guardado en: {archivo_csv}")
    
    # Mostrar información del dataset
    print("\n" + "="*60)
    print("RESUMEN DEL DATASET")
    print("="*60)
    print(f"Total de registros: {len(df_ventas)}")
    print(f"Período: {df_ventas['fecha'].min().date()} a {df_ventas['fecha'].max().date()}")
    print(f"\nProductos únicos: {df_ventas['producto'].nunique()}")
    
    # Calcular ingreso total
    df_ventas['ingreso_total'] = df_ventas['cantidad'] * df_ventas['precio']
    ingreso_total = df_ventas['ingreso_total'].sum()
    print(f"Ingreso total: €{ingreso_total:,.2f}")
    
    # Mostrar primeras filas
    print("\n" + "="*60)
    print("PRIMERAS 10 FILAS")
    print("="*60)
    print(df_ventas.head(10).to_string(index=False))
    
    # Estadísticas por producto
    print("\n" + "="*60)
    print("TOP 5 PRODUCTOS POR INGRESO TOTAL")
    print("="*60)
    producto_ventas = df_ventas.groupby('producto').agg({
        'cantidad': 'sum',
        'precio': 'mean',
        'ingreso_total': 'sum'
    }).sort_values('ingreso_total', ascending=False)
    producto_ventas.columns = ['Total Vendido', 'Precio Promedio', 'Ingreso Total']
    print(producto_ventas.head().to_string())

