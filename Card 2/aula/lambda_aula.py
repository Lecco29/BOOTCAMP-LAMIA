

numerosaleatorios = [5, 3, 30, 48, 54, 85, 22, 96, 75]

pares = list(filter(lambda x: x % 2 == 0, numerosaleatorios)) #usando a função lambda para filtrar os numeros pares
print(pares) 

print(filter(lambda x: x % 2 == 0, numerosaleatorios)) # sem o list ele mostra só o objeto filter e não a lista

dobro_pares = [x * 2 for x in numerosaleatorios if x % 2 == 0] # list comprehension, faz o filter e o map numa linha só
print(dobro_pares)
