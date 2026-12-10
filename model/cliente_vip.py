from model.cliente import Cliente


class ClienteVip(Cliente):
    TIPO = "vip"
    DESCONTO = 0.5  # 50% de desconto

    def calcular_desconto(self, valor):
        return valor * (1 - self.DESCONTO)
