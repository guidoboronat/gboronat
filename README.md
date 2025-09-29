Quiero crear un repositorio en Python para análisis de opciones de BTC en Binance.
El objetivo es:
1. Descargar datos históricos de opciones (call/put) y de BTCUSDT spot desde la API de Binance.
2. Sincronizar ambas series en la misma frecuencia temporal.
3. Comparar sus evoluciones con gráficos (normalización base 100, scatter de retornos, correlaciones móviles).
4. Calcular métricas estadísticas (correlación contemporánea, con lags, rolling correlation).
5. Guardar todo en CSV para reproducibilidad.
6. Preparar funciones genéricas para que luego pueda crear modelos predictivos sobre la relación spot-opciones.

Requisitos del código:
- Usar `requests`, `pandas`, `numpy`, `matplotlib` y `python-dateutil`.
- Estructurar el proyecto en carpetas: `data/`, `notebooks/`, `scripts/`, `models/`.
- Cada notebook debe ser reproducible: primero descarga datos, luego hace análisis gráfico y estadístico.
- Documentar cada función con docstrings claros (qué hace, parámetros, retornos).
- Incluir ejemplos de uso con símbolos reales (`BTC-251010-117000-C`, etc.).
- Manejar errores comunes (símbolo inexistente, ventana de fechas sin datos).
- Código limpio, estilo PEP8, con variables en inglés.

Genera:
- Un módulo `binance_data.py` con funciones para listar símbolos de opciones y descargar klines (spot y options).
- Un notebook de ejemplo `01_btc_vs_option.ipynb` que descargue una opción y BTC spot, los compare gráficamente y calcule correlaciones.
- Un README.md con explicación breve del objetivo del repo y cómo correr los ejemplos.

