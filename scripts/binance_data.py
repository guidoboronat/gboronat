"""
binance_data.py
Funciones para descargar y procesar datos de opciones y spot de BTC desde la API de Binance.
Requiere: requests, pandas, numpy, python-dateutil
"""
import requests
import pandas as pd
import numpy as np
from dateutil import parser
from typing import List, Optional, Tuple

BASE_URL = "https://eapi.binance.com"
SPOT_URL = "https://api.binance.com"


def list_option_symbols(underlying: str = "BTC") -> List[str]:
    """
    Lista todos los símbolos de opciones disponibles para un subyacente en Binance.
    
    Parámetros:
        underlying (str): Símbolo del subyacente (ej: 'BTC').
    Retorna:
        List[str]: Lista de símbolos de opciones (ej: ['BTC-251010-117000-C', ...])
    """
    url = f"{BASE_URL}/eapi/v1/exchangeInfo"
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        return [s['symbol'] for s in data['symbols'] if s['underlying'] == underlying]
    except Exception as e:
        print(f"Error al listar símbolos: {e}")
        return []


def get_option_klines(symbol: str, interval: str = "5m", start_time: Optional[str] = None, end_time: Optional[str] = None, limit: int = 1500) -> pd.DataFrame:
    """
    Descarga klines (velas) históricas para una opción de Binance.
    
    Parámetros:
        symbol (str): Símbolo de la opción (ej: 'BTC-251010-117000-C').
        interval (str): Intervalo de las velas (ej: '5m', '1h').
        start_time (str): Fecha/hora inicial (ISO 8601 o 'YYYY-MM-DD HH:MM:SS').
        end_time (str): Fecha/hora final (ISO 8601 o 'YYYY-MM-DD HH:MM:SS').
        limit (int): Máximo de velas a descargar por request (máx 1500).
    Retorna:
        pd.DataFrame: DataFrame con columnas ['open_time', 'open', 'high', 'low', 'close', 'volume', ...]
    """
    url = f"{BASE_URL}/eapi/v1/klines"
    params = {
        "symbol": symbol,
        "interval": interval,
        "limit": limit
    }
    if start_time:
        params["startTime"] = int(parser.parse(start_time).timestamp() * 1000)
    if end_time:
        params["endTime"] = int(parser.parse(end_time).timestamp() * 1000)
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if not data:
            raise ValueError("No se encontraron datos para el símbolo y rango de fechas especificados.")
        df = pd.DataFrame(data, columns=[
            'open_time', 'open', 'high', 'low', 'close', 'volume',
            'close_time', 'quote_asset_volume', 'number_of_trades',
            'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume'
        ])
        df['open_time'] = pd.to_datetime(df['open_time'], unit='ms')
        df['close_time'] = pd.to_datetime(df['close_time'], unit='ms')
        for col in ['open', 'high', 'low', 'close', 'volume']:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        return df
    except Exception as e:
        print(f"Error al descargar klines de opción: {e}")
        return pd.DataFrame()


def get_spot_klines(symbol: str = "BTCUSDT", interval: str = "5m", start_time: Optional[str] = None, end_time: Optional[str] = None, limit: int = 1000) -> pd.DataFrame:
    """
    Descarga klines (velas) históricas para un símbolo spot de Binance.
    
    Parámetros:
        symbol (str): Símbolo spot (ej: 'BTCUSDT').
        interval (str): Intervalo de las velas (ej: '5m', '1h').
        start_time (str): Fecha/hora inicial (ISO 8601 o 'YYYY-MM-DD HH:MM:SS').
        end_time (str): Fecha/hora final (ISO 8601 o 'YYYY-MM-DD HH:MM:SS').
        limit (int): Máximo de velas a descargar por request (máx 1000).
    Retorna:
        pd.DataFrame: DataFrame con columnas ['open_time', 'open', 'high', 'low', 'close', 'volume', ...]
    """
    url = f"{SPOT_URL}/api/v3/klines"
    params = {
        "symbol": symbol,
        "interval": interval,
        "limit": limit
    }
    if start_time:
        params["startTime"] = int(parser.parse(start_time).timestamp() * 1000)
    if end_time:
        params["endTime"] = int(parser.parse(end_time).timestamp() * 1000)
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if not data:
            raise ValueError("No se encontraron datos para el símbolo y rango de fechas especificados.")
        df = pd.DataFrame(data, columns=[
            'open_time', 'open', 'high', 'low', 'close', 'volume',
            'close_time', 'quote_asset_volume', 'number_of_trades',
            'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume', 'ignore'
        ])
        df['open_time'] = pd.to_datetime(df['open_time'], unit='ms')
        df['close_time'] = pd.to_datetime(df['close_time'], unit='ms')
        for col in ['open', 'high', 'low', 'close', 'volume']:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        return df
    except Exception as e:
        print(f"Error al descargar klines spot: {e}")
        return pd.DataFrame()
