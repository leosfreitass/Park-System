from model.veiculo import Veiculo


class Moto(Veiculo):
    def calcular_tarifa(self, horas):
        return 5 * horas

# Moto pega os valores dos atributos da classe Veículo e faz o calculo sobre o valor que o estacionamento cobra pela moto