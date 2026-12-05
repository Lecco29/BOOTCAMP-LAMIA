#!python3

idade = 5
# Condicional
if idade > 18:
    print("Maior de idade")
else:
    print("Menor de idade")

# Laço de repetição
for i in range(5): # o range vai do 0 até o 4
    print(i)

# o while repete enquanto a condição for verdadeira, bem simples mesmo
while idade < 30:
    idade += 1
    print(idade)

nota = 6
if nota >= 7:
    print("aprovado")
elif nota >= 5: # elif para testar outra condição quando o if der falso
    print("recuperação")
else:
    print("reprovado")

for i in range(10):
    if i == 2:
        continue # para pular essa volta e ir para a proxima
    if i == 5:
        break # para parar o laço na hora
    print(i)
