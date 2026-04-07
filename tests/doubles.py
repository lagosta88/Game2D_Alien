from src.desconto import IDdesconto

class StubSemDesconto(IDdesconto):
    def calcular(self, valor):
        return 0