import os
import requests
from dotenv import load_dotenv
from typing import Dict, Any, List

load_dotenv()


def omie_requests(
    call: str,
    param: List[Dict[str, Any]],
    url: str,
) -> Dict[str, Any]:
    """
    Envia uma requisição para a API da Omie e retorna a resposta.

    Args:
        call (str): O nome do método a ser chamado na API da Omie.
        param (List[Dict[str, Any]]): url (str, optional): A URL do endpoint
        da API. O padrão é o endpoint de produtos.

    Returns:
        Dict[str, Any]: Um dicionário com os dados da resposta da API.
    """
    try:
        app_key = os.getenv("API_KEY")
        app_secret = os.getenv("API_SECRET")

        if not all([app_key, app_secret]):
            raise KeyError("Variáveis de ambiente não definidas.")

        payload = {
            "call": call,
            "app_key": app_key,
            "app_secret": app_secret,
            "param": param,
        }

        headers = {"Content-Type": "application/json"}

        response = requests.post(url, headers=headers, json=payload)

        # Lança uma exceção para códigos de erro HTTP (4xx, 5xx)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        error_message = f"Erro na comunicação com a API Omie: {e}"
        if e.response is not None:
            try:
                omie_error = e.response.json()
                fault_string = omie_error.get("faultstring", "N/A")
                error_message = (
                    f"Erro retornado pela API Omie: {fault_string} "
                    f"(HTTP Status: {e.response.status_code})"
                )
            except ValueError:
                error_message = (
                    "A API Omie retornou um erro não-JSON. "
                    f"HTTP Status: {e.response.status_code}"
                )

        print(error_message)
        raise

    except KeyError as e:
        print(f"Erro de configuração: {e}")
        raise
