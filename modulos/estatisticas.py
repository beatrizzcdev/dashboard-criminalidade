# Quantidade de resgistro da base
def quantidade_registros(dados):
    return len(dados)

#funcao - soma dos valores
def calcular_soma(dados):
    soma = 0
    for registro in dados:
        soma = soma + int(registro["valor"])
    return soma

# media dos valores
def calcular_media(dados):
    quantidade = quantidade_registros(dados)
    if quantidade == 0:
        return 0
    soma = calcular_soma(dados)
    return soma / quantidade

# encontrar o maior valor
def calcular_maximo(dados):
    if len(dados) == 0:
        return 0 
    maior = int(dados[0]["valor"])
    for registro in dados:
        valor = int(registro["valor"])
        if valor > maior:
            maior = valor
    return maior

# encontrar o menor valor
def calcular_minimo(dados):
    if len(dados) == 0:
        return 0 
    menor = int(dados[0]["valor"])
    for registro in dados:
        valor = int(registro["valor"])
        if valor < menor :
            menor = valor
    return menor

# distribuição de ranking
#registros por categoria

# funcao contar por categoria
def contar_por_categoria(dados):
    frequencia = {}
    for registro in dados:
        categoria = registro["regiao_id"]
        if categoria in frequencia:
            frequencia[categoria] += 1
        else:
            frequencia[categoria] = 1
    return frequencia

# percentual
def calcular_percentual(dados):
    frequencia = contar_por_categoria(dados)
    total = quantidade_registros(dados)
    percentuais = {}

    if total == 0:
        return percentuais
    for categoria, quantidade in frequencia.items():
        percentuais[categoria] = (quantidade / total) * 100
    return percentuais

# maiores valores
def top_maiores(dados):
    dados_ordenados = sorted(
        dados, key=lambda registro: int(registro["valor"]), 
        reverse= True
    )
    return dados_ordenados[:10]
# menores valores
def top_menores(dados):
    dados_ordenados = sorted(
        dados, key=lambda registro: int(registro["valor"]), 
    )
    return dados_ordenados[:10]

# analise exploratoria
#evolução dos valores

#valor por ano
def calculo_anual(dados):
    evolucao = {}
    for registro in dados:
        ano = registro["periodo"][:4]
        valor = int(registro["valor"])
        if ano in evolucao:
            evolucao[ano] += valor
        else:
            evolucao[ano] = valor
    return evolucao

#comparar
def compara_periodos(evolucao):
    anos = sorted(evolucao.keys())
    comparacoes = {}
    for i in range(1, len(anos)):
        ano_anterior = anos[i - 1]
        ano_atual = anos[i]

        diferenca = evolucao[ano_atual] - evolucao[ano_anterior]
        comparacoes[ano_atual] = diferenca
    return comparacoes

#variacao percentual
def variacao(evolucao):
    anos = sorted(evolucao.keys())
    variacoes = {}
    for i in range(1, len(anos)):
        ano_anterior = anos[i - 1]
        ano_atual = anos[i]
        valor_anterior = evolucao[ano_anterior]
        valor_atual = evolucao[ano_atual]
        if valor_anterior == 0:
            variacoes[ano_atual] = None
        else:
            variacao = (
                (valor_atual - valor_anterior) / valor_anterior
            ) * 100
            variacoes[ano_atual] = variacao
    return variacoes