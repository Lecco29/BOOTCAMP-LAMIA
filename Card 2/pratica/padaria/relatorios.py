# funções de relatorio usando programação funcional
from functools import reduce # o reduce precisa ser importado


# funcao para somar o valor de todos os bolos com map e reduce
def total(bolos):
    valores = map(lambda b: b.preco * b.quantidade, bolos) 
    return reduce(lambda a, b: a + b, valores) 


# funcao para pegar só os bolos que estão acabando com filter
def acabando(bolos):
    return list(filter(lambda b: b.quantidade < 3, bolos))


# funcao para pegar os sabores sem repetir
def sabores(bolos):
    lista = [b.sabor for b in bolos] 
    return set(lista)




# funcao que recebe varios valores com *args, chega como tupla
def vendas(*valores):
    return sum(valores)



# funcao que recebe varios valores com nome com **kwargs, chega como dicionario
def resumo(**dados):
    for chave in dados:
        print(chave, ":", dados[chave])
