from model.cliente import Cliente


class ClienteVip(Cliente):
    def calcular_desconto(self, valor):
        return valor * 0.5  # 50% de desconto
