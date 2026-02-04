"""
Funções utilitárias para ingestão de dados.
"""

import logging
from datetime import datetime
from pathlib import Path

import pandas as pd
import requests


def setup_logging():
    """Configura logging para arquivo e console."""
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / f"ingestion_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )

    logging.info("Logging iniciado com sucesso.")


def fetch_api_data():
    """Consome a API e retorna dados crus."""
    url = "https://dummyjson.com/products"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        products = data.get("products", [])
        logging.info(f"Dados recebidos da API: {len(products)} registros.")

        return products

    except requests.RequestException as error:
        logging.error(f"Erro ao consumir API: {error}")
        raise


def normalize_data(raw_data):
    """
    Normaliza dados crus da API para estrutura tabular simples.
    Retorna lista de dicionários.
    """
    normalized = []

    for item in raw_data:
        record = {
            "product_id": item.get("id"),
            "title": item.get("title"),
            "category": item.get("category"),
            "price": item.get("price"),
            "rating": item.get("rating"),
            "stock": item.get("stock"),
            "brand": item.get("brand")
        }
        normalized.append(record)

    logging.info(f"Dados normalizados: {len(normalized)} registros.")
    return normalized


def save_to_parquet(normalized_data):
    """Salva dados normalizados em arquivo Parquet."""
    df = pd.DataFrame(normalized_data)

    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    file_name = f"products_{datetime.now().strftime('%Y%m%d')}.parquet"
    output_path = output_dir / file_name

    df.to_parquet(output_path, index=False)

    logging.info(f"Dados salvos em Parquet: {output_path}")


def check_parquet(n_rows: int = 10):
    """
    Lê o arquivo Parquet mais recentemente gerado em data/raw
    e exibe um preview simples.
    """
    parquet_dir = Path("data/raw")
    parquet_files = list(parquet_dir.glob("*.parquet"))

    if not parquet_files:
        raise FileNotFoundError("Nenhum arquivo parquet encontrado em data/raw")

    latest_parquet = max(parquet_files, key=lambda p: p.stat().st_mtime)

    df = pd.read_parquet(latest_parquet)

    logging.info(f"Último parquet gerado: {latest_parquet.name}")
    logging.info(df.head(n_rows))

    return df
