from model.cliente import Cliente


class ClienteMensalista(Cliente):
    TIPO = "mensalista"

    def calcular_desconto(self, valor):
        return 0.0  # não paga por utilização
