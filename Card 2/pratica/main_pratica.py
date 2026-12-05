#!python3


from padaria.bolos_pratica import Bolo, BoloConfeitado
from padaria.relatorios_pratica import total, acabando, sabores, vendas, resumo

# pratica do card 2, um pequeno controle de estoque de uma padaria

# funcao para ver a situação do bolo no estoque
def situacao(bolo):
    if bolo.quantidade == 0:
        return "esgotado"
    elif bolo.quantidade < 3:
        return "acabando"
    else:
        return "ok"


# funcao para assar mais bolo até ter pelo menos 3
def assar(bolo):
    while bolo.quantidade < 3:
        bolo.quantidade += 1



# aqui eu fiz para testar a classe Bolo e BoloConfeitado e também as funções do módulo relatorios
if __name__ == "__main__": 
    estoque = []
    qtd = int(input("quantos bolos quer cadastrar? "))


    # para cadastrar cada bolo que o usuario digitar
    for i in range(qtd):
        sabor = input("sabor: ")
        preco = float(input("preço: ")) 
        quantidade = int(input("quantidade: "))
        cobertura = input("cobertura (aperta enter se não tiver): ")

        # se não tiver cobertura vira Bolo e se tiver vira BoloConfeitado
        if cobertura == "":
            estoque.append(Bolo(sabor, preco, quantidade))
        else:
            estoque.append(BoloConfeitado(sabor, preco, quantidade, cobertura))


    for b in estoque:
        print(b.descrever(), "->", situacao(b))
    # o setter não deixa
    estoque[0].preco = -10 


    # assa mais só dos bolos que estão acabando
    for b in acabando(estoque):
        assar(b)


    resumo(sabores = sabores(estoque), estoque = total(estoque), vendido = vendas(60, 35, 70))
