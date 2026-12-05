# classe do produto, cada produto criado vira um objeto
class Produto:
    # funcao construtora, roda quando cria o produto, o preço começa em 1.99 se não passar nada
    def __init__(self, nome, preco=1.99, desc=0):
        self.nome = nome
        self.__preco = preco # o __ deixa o preço privado
        self.desc = desc

    # funcao para calcular o preço com desconto, o property deixa usar como atributo
    @property
    def preco_final(self):
        return (1 - self.desc) * self.preco

    # funcao para ler o preço privado
    @property
    def preco(self):
        return self.__preco

    # funcao para mudar o preço, só aceita se for maior que zero
    @preco.setter
    def preco(self, novo_preco):
        if novo_preco > 0:
            self.__preco = novo_preco


# classe mãe do carro
class Carro:
    # funcao construtora, o carro começa parado
    def __init__(self):
        self.velocidade = 0

    # funcao para aumentar a velocidade do carro
    def acelerar(self, d):
        self.velocidade += d
        return self.velocidade


# classe filha, herda tudo do Carro
class Uno(Carro):
    # funcao para acelerar de 2 em 2, o super chama o acelerar do pai
    def acelerar(self):
        return super().acelerar(2)


# classe para mostrar classmethod e staticmethod
class Contador:
    contador = 0 # atributo da classe, é o mesmo para todos os objetos

    # funcao da classe para somar um no contador
    @classmethod
    def inc(cls):
        cls.contador += 1
        return cls.contador

    # funcao da classe para tirar um do contador
    @classmethod
    def dec(cls):
        cls.contador -= 1
        return cls.contador

    # funcao estatica, não usa self nem cls, só soma um no numero
    @staticmethod
    def maisum(n):
        return n + 1


# aqui eu testo as classes
if __name__ == "__main__":
    p = Produto("caneta", 10, 0.5)
    print(p.preco_final)
    p.preco = -5 # o setter ignora preço negativo
    print(p.preco)
    p.preco = 20
    print(p.preco_final)

    u = Uno()
    print(u.acelerar())
    print(u.acelerar())

    c1 = Contador()
    print(c1.inc())
    print(c1.inc())
    print(Contador.maisum(5))
