import calendar
import time
from omie_requests import omie_requests
from datetime import datetime
from change_account_pay import change_account_pay

API_URL = "https://app.omie.com.br/api/v1/financas/contapagar/"
PAGE_SIZE = 300

param = [
    {
        "pagina": 1,
        "apenas_importado_api": "N",
        "registros_por_pagina": PAGE_SIZE,
        # "filtrar_por_data_de": "07/08/2025",
        # "filtrar_por_data_ate": "07/08/2025",
        "filtrar_por_registro_de": "01/12/2024",
        # "filtrar_por_cpf_cnpj": "",
        # "filtrar_apenas_alteracao": "S",
        # "filtrar_por_status": "PAGO",
    }
]

# FGTS - 2.03.07
# Aluguel - 2.04.01
# SN - 2.06.99
# ICMS - 2.06.01
# Adiantamento - 2.03.02
# 13º Salário - 2.03.05
# Salário - 2.03.01
# Comissões Funcionarios - 2.02.01
categories_filter = ["2.03.02", "2.02.01", "2.03.01"]

try:
    response = omie_requests(
        call="ListarContasPagar",
        param=param,
        url=API_URL,
    )

    print(f"Pagina: {response.get('pagina', 'N/A')}")
    print(f"Total de Paginas: {response.get('total_de_paginas', 'N/A')}")
    print(f"Registros: {response.get('registros', 'N/A')}")
    print(f"Total de Registros: {response.get('total_de_registros', 'N/A')}")
    print(f"Contas a pagar {len(response.get('conta_pagar_cadastro', 0))}")

    for conta in response.get("conta_pagar_cadastro", []):
        if conta.get("codigo_categoria", "") in categories_filter:
            data_previsao = conta.get("data_previsao", "N/A")
            codigo_lancamento_omie = conta.get("codigo_lancamento_omie", "N/A")
            if "N/A" not in (data_previsao, codigo_lancamento_omie):
                data = datetime.strptime(data_previsao, "%d/%m/%Y")
                data_competencia_mes = data.month - 1

                if data_competencia_mes == 0:
                    data_competencia_mes = 12
                    data_competencia_ano = data.year - 1
                else:
                    data_competencia_ano = data.year

                data_competencia_dia = calendar.monthrange(
                    data_competencia_ano, data_competencia_mes
                )[1]

                data_competencia = datetime(
                    data_competencia_ano, data_competencia_mes, data_competencia_dia
                ).strftime("%d/%m/%Y")

                time.sleep(0.5)  # Para evitar atingir o limite de requisições da API
                change_account_pay(
                    API_URL,
                    [
                        {
                            "codigo_lancamento_omie": codigo_lancamento_omie,
                            "data_entrada": data_competencia,
                        }
                    ],
                )

            else:
                print("Data de previsão não encontrada.")
                continue

except KeyError as e:
    print(f"Erro de configuração: {e}")
