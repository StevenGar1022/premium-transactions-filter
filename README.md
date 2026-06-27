# Sistema de Análisis y Registro de Transferencias Bancarias

Este script en Python automatiza el procesamiento de historiales financieros en formato CSV. 
Su objetivo principal es filtrar, validar y extraer transferencias de alto valor (categoría Premium) para generar un reporte consolidado.

## Características
* **Validación de Datos:** Verifica de forma estricta la estructura de cada registro para evitar corrupción de datos.
* **Segmentación Dinámica:** Identifica de forma automática transferencias iguales o superiores a $10,000 para el segmento Premium.
* **Control de Excepciones:** Implementa bloques de contingencia para la apertura y escritura segura de archivos.

## Requisitos
* Python 3.x

## Estructura de Datos (CSV)
El script espera un archivo de entrada llamado 'transferencias_bancarias.csv' con la siguiente estructura de 4 columnas:
'Cuenta_origen, Cuenta_destino, Monto, Fecha'

## Uso e Instalación
1. Clona este repositorio o descarga el script.
2. Coloca tu base de datos 'transferencias_bancarias.csv' en la carpeta raíz.
3. Ejecuta el programa desde tu terminal:
   '''bash
   python nombre_de_tu_script.py
   '''
4. El sistema exportará un nuevo reporte limpio llamado 'transferencias_bancarias_premium.csv' que incluye únicamente la cuenta de origen y el monto filtrado.
