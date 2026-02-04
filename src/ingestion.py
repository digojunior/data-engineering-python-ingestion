"""
Pipeline de ingestão de dados via API.

Responsabilidades:
- Controlar o fluxo principal
- Chamar funções utilitárias
- Gerenciar execução e logs
"""

import logging
from utils import (
    setup_logging,
    fetch_api_data,
    normalize_data,
    save_to_parquet,
    check_parquet
)


def main():
    setup_logging()
    logging.info("Pipeline de ingestão iniciado.")

    raw_data = fetch_api_data()
    normalized_data = normalize_data(raw_data)

    # Inspeção controlada dos dados normalizados
    logging.info(f"Exemplo de dado normalizado (1º registro): {normalized_data[0]}")

    save_to_parquet(normalized_data)

    # Checa o último parquet gerado
    check_parquet()

    logging.info("Pipeline finalizado com sucesso.")


if __name__ == "__main__":
    main()
