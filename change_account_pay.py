from omie_requests import omie_requests
from datetime import datetime


def change_account_pay(url, param):
    """
    Função para alterar contas a pagar na API Omie.
    """
    try:
        response = omie_requests(call="AlterarContaPagar", param=param, url=url)

        codigo_lancamento_omie = response.get("codigo_lancamento_omie", "N/A")
        descricao_status = response.get("descricao_status", "N/A")
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(f"{time} - {codigo_lancamento_omie} {descricao_status}\n")

    except KeyError as e:
        print(f"Erro de na alteração da conta a pagar: {e}")
