
# os dois conjuntos não repete elemento e não tem ordem...
conjunto1 = {2,5,9} 
conjunto2 = {9,8,2}

#função para remover adicionar um elemento no conjunto
conjunto1.add(8) 
uniao = conjunto1 | conjunto2

#esse print mostra a união entre os conjuntos
print(uniao) 
print( conjunto1 & conjunto2) # a interseção entre os conjuntos