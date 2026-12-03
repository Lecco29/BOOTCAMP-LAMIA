# classes da padaria, a classe Bolo é a forma e cada bolo criado é um objeto


# classe mãe, a forma do bolo
class Bolo:
    feitos = 0 # atributo da classe, conta todos os bolos criados

    # funcao construtora, roda sozinha quando o bolo é criado e preenche os atributos
    def __init__(self, sabor, preco, quantidade = 0):
        self.sabor = sabor
        self.__preco = preco # o __ deixa o preço privado
        self.quantidade = quantidade
        Bolo.contar()

    # funcao para ler o preço como se fosse atributo
    @property
    def preco(self):
        return self.__preco

    # funcao para não deixar preço zero ou negativo
    @preco.setter
    def preco(self, novo):
        if novo > 0:
            self.__preco = novo
        else:
            print("preço invalido, não mudei o preço")

    # funcao da classe inteira, conta mais um bolo criado
    @classmethod
    def contar(cls):
        cls.feitos += 1

    # funcao que não usa self nem cls, só coloca o R$ no valor
    @staticmethod
    def formatar(valor):
        return f"R$ {valor:.2f}"

    # funcao para descrever o bolo, o self é o proprio bolo que chamou
    def descrever(self):
        return f"bolo de {self.sabor} - {Bolo.formatar(self.preco)} - {self.quantidade} un."


# classe filha, herança, aproveita tudo do Bolo
class BoloConfeitado(Bolo):
    # funcao construtora, usa a do pai e coloca a cobertura
    def __init__(self, sabor, preco, quantidade, cobertura):
        super().__init__(sabor, preco, quantidade)
        self.cobertura = cobertura

    # funcao para usar a descrição do pai e falar a cobertura
    def descrever(self):
        texto = super().descrever()
        return texto + " com " + self.cobertura
