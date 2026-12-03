class Produto:
    def __init__(self, nome, preco=1.99, desc=0):
        self.nome = nome
        self.__preco = preco
        self.desc = desc

    @property
    def preco_final(self):
        return (1 - self.desc) * self.preco

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, novo_preco):
        if novo_preco > 0:
            self.__preco = novo_preco


class Carro:
    def __init__(self):
        self.velocidade = 0

    def acelerar(self, d):
        self.velocidade += d
        return self.velocidade


class Uno(Carro):
    def acelerar(self):
        return super().acelerar(2)


class Contador:
    contador = 0

    @classmethod
    def inc(cls):
        cls.contador += 1
        return cls.contador

    @classmethod
    def dec(cls):
        cls.contador -= 1
        return cls.contador

    @staticmethod
    def maisum(n):
        return n + 1


if __name__ == "__main__":
    p = Produto("caneta", 10, 0.5)
    print(p.preco_final)
    p.preco = -5          # o setter ignora preço negativo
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
