from modulos.importacao import importar_csv
from modulos.armazenamento import armazenar_dados
from modulos.consultas import menu_datasets
from modulos.relatorio import menu_relatorio

from modulos.estatisticas import (
    quantidade_registros,
    calcular_soma,
    calcular_media,
    calcular_maximo,
    calcular_minimo,
    contar_por_categoria,
    calcular_percentual,
    top_maiores,
    top_menores,
    calculo_anual,
    compara_periodos,
    variacao
)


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

datasets = {
    "jovens": dados_armazenados["dados/Homicidios_de_Jovens_paises_regioes_regioes_dados.csv"],
    "mulheres": dados_armazenados["dados/Homicidios_Mulheres_paises_regioes_regioes_dados.csv"],
    "armas": dados_armazenados["dados/Obitos_por_Armas_de_Fogo_paises_regioes_regioes_dados.csv"],
    "suicidios": dados_armazenados["dados/Suicidios_paises_regioes_estados_regioes_dados.csv"]
}

def menu_estatisticas(datasets):
    while True:
        print("\n===== Menu de Estatísticas =====")
        print("1 - Homicídios de jovens")
        print("2 - Homicídios de mulheres")
        print("3 - Homicídios por armas de fogo")
        print("4 - Suicídios")
        print("0 - Voltar")

        opcao = input("Digite uma opção: ")

        if opcao == "1":
            dados = datasets["jovens"]
        elif opcao == "2":
            dados = datasets["mulheres"]
        elif opcao == "3":
            dados = datasets["armas"]
        elif opcao == "4":
            dados = datasets["suicidios"]
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
            continue

        print("\n===== Resultados Estatísticos =====")
        print("Quantidade de registros:", quantidade_registros(dados))
        print("Soma dos valores:", calcular_soma(dados))
        print("Média:", calcular_media(dados))
        print("Maior valor:", calcular_maximo(dados))
        print("Menor valor:", calcular_minimo(dados))

        print("\nquantidade por região:")
        print(contar_por_categoria(dados))

        print("\npercentual de registros por região:")
        print(calcular_percentual(dados))

        print("\n10 maiores valores:")
        for registro in top_maiores(dados):
            print(registro)

        print("\n10 menores valores:")
        for registro in top_menores(dados):
            print(registro)

        evolucao = calculo_anual(dados)

        print("\ntotal por ano:")
        print(evolucao)

        print("\ndiferença entre períodos:")
        print(compara_periodos(evolucao))

        print("\nvariação percentual:")
        print(variacao(evolucao))

def menu_principal():
    while True:
        print("\n===== Dashboard de Criminalidade =====")
        print("1 - Consultas")
        print("2 - Estatísticas")
        print("3 - Relatório")
        print("0 - Sair")

        opcao = input("escolha uma opção: ")

        if opcao == "1":
            menu_datasets(datasets)
        elif opcao == "2":
            menu_estatisticas(datasets)
        elif opcao == "3":
            menu_relatorio(datasets)
        elif opcao == "0":
            print("programa encerrado.")
        else:
            print("opção inválida.")

menu_principal()