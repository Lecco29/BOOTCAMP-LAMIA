from functools import reduce

def saudação():
    print('boa tarde') #uma função que vai retornar um print

saudação()

def saudação1(nome):
    print(f'bom dia, {nome}')  # aqui mostra uma função que com parametros de entrada


saudação1('maria')


nota = [8.8, 3.1, 5.5]

# funcao para criar outra funcao que soma o delta na nota..
def somar_nota(delta):
    def somar(nota): # essa  funcao de dentro lembra o delta mesmo depois que a de fora termina
        return nota + delta
    return somar

notas_finais = list(map(somar_nota(1.5), nota))  # ultilizandio o map para copiar a lista e alterar os valores atraves da função
print(notas_finais) 

numeros = [5, 3, 1, 4, 7]

# a funcao somar foi criaada para somar dois numeros no qual foi usada no reduce
def somar(a,b):
    return a + b

resultado = reduce(somar, numeros, 0) # o reduce vai somando a lista toda até sobrar um valor so
print(resultado)


def saudação1(nome, idade):
    print(f'bom dia, {nome}, voce tem {idade} anos') # mesmo nome da de cima, a ultima substitui a primeira

saudação1('leo', 18) # agora ficou bom, pois se chamar só com o nome agora da erro porque o python não tem sobrecarga


def soma_tudo(*numeros): # *args recebe varios valores e chega como tupla
    print(type(numeros))
    return sum(numeros)

print(soma_tudo(1, 2, 3, 4))


def dados_aluno(**dados): # **kwargs recebe varios valores com nome e chega como dicionario
    print(type(dados))
    return dados

print(dados_aluno(nome = 'leo', nota = 9.5))
