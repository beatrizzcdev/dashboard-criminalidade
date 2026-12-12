from modulos.importacao import importar_csv
from modulos.armazenamento import armazenar_dados

arquivos = [
    "dados/Homicidios_de_Jovens_paises_regioes_regioes_dados.csv",
    "dados/Homicidios_Mulheres_paises_regioes_regioes_dados.csv",
    "dados/Obitos_por_Armas_de_Fogo_paises_regioes_regioes_dados.csv",
    "dados/Suicidios_paises_regioes_estados_regioes_dados.csv"
]

dados_armazenados = {}

for arquivo in arquivos:
    dados = importar_csv(arquivo)

    registros = armazenar_dados(dados)
    dados_armazenados[arquivo] = registros