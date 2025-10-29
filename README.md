# 📊 Análisis de Ventas con Datos Sintéticos

Proyecto de análisis de datos de ventas generando información sintética y realizando análisis estadísticos con visualizaciones.

## 📝 Descripción

Este proyecto consta de dos componentes principales:

1. **Generación de datos sintéticos**: Script que crea un dataset realista de ventas con información de productos, fechas, cantidades y precios.
2. **Análisis de datos**: Script que procesa los datos generados y crea visualizaciones con gráficos de barras.

## 🚀 Características

- ✅ Datos distribuidos en los últimos 12 meses
- ✅ Análisis de ventas por mes
- ✅ Identificación de productos más vendidos
- ✅ Generación automática de gráficos
- ✅ Datos realistas con variaciones de precios

## 📁 Estructura del Proyecto

```
Curso_IA_Python_informe/
├── generar_ventas_sinteticas.py    # Script para generar datos
├── analisis.py                      # Script para analizar datos
├── datos_ventas.csv                 # Dataset de ventas
├── ventas_por_mes.png               # Gráfico de ventas mensuales
├── top5_productos.png               # Gráfico top 5 productos
└── README.md                        # Este archivo
```

## 🔧 Requisitos

- Python 3.x
- pandas
- numpy
- matplotlib

## 📦 Instalación

```bash
pip install pandas numpy matplotlib
```

## 🎯 Uso

### 1. Generar Datos Sintéticos

Ejecuta el script para generar el dataset de ventas:

```bash
python generar_ventas_sinteticas.py
```

Esto creará el archivo `datos_ventas.csv` con 1000 registros de ventas.

**Parámetros configurables:**
- Modifica `num_registros=1000` en la línea 89 para cambiar la cantidad de registros

### 2. Analizar Datos

Ejecuta el script de análisis:

```bash
python analisis.py
```

Este script realizará:
- 📊 Cálculo de ventas totales por mes
- 🏆 Identificación del producto más vendido y con mayores ingresos
- 📈 Generación de gráficos de barras

## 📊 Estructura de los Datos

El dataset `datos_ventas.csv` contiene las siguientes columnas:

| Columna | Descripción | Tipo |
|---------|-------------|------|
| fecha | Fecha de la venta | datetime |
| producto | Nombre del producto | string |
| cantidad | Número de unidades vendidas | int |
| precio | Precio unitario en euros | float |

## 🎨 Productos Incluidos

El dataset incluye 20 productos diferentes:
- Laptop Dell
- Mouse Inalámbrico
- Teclado Mecánico
- Monitor Samsung
- Impresora HP
- Webcam Logitech
- Auriculares Sony
- Disco Duro Externo
- Pendrive USB
- Mousepad RGB
- Silla Gamer
- Escritorio Escandinavo
- Lámpara LED
- Ventilador USB
- Cargador Inalámbrico
- Power Bank
- Base Notebook
- Funda Laptop
- Hub USB-C
- Adaptador HDMI

## 📈 Análisis Realizado

1. **Ventas por Mes**: Comparación mensual de ingresos totales
2. **Producto Más Vendido**: Análisis por cantidad de unidades
3. **Mayores Ingresos**: Análisis por ingresos monetarios
4. **Top 5 Productos**: Visualización de los productos más rentables

## 🖼️ Gráficos Generados

- `ventas_por_mes.png`: Gráfico de barras mostrando las ventas mensuales
- `top5_productos.png`: Gráfico de barras con los 5 productos de mayor ingreso

## 💡 Ejemplo de Uso

```python
import pandas as pd

# Cargar datos
df = pd.read_csv('datos_ventas.csv')
df['fecha'] = pd.to_datetime(df['fecha'])

# Calcular ingresos totales
df['ingreso_total'] = df['cantidad'] * df['precio']
total = df['ingreso_total'].sum()

print(f"Ingresos totales: €{total:,.2f}")
```

## 📝 Notas

- Los precios tienen una variación del ±15% respecto al precio base
- Las cantidades oscilan entre 1-3 unidades (85% de probabilidad) y 4-10 unidades (15% de probabilidad)
- Las fechas están distribuidas a lo largo de los últimos 12 meses

## 🤝 Contribuir

Este es un proyecto educativo. Siéntete libre de modificarlo y adaptarlo a tus necesidades.

## 📄 Licencia

Proyecto educativo sin restricciones de uso.

---

**Autor**: Curso IA Python  
**Fecha**: 2025

