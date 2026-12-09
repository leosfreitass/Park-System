import json
from model.vaga import Vaga

class Estacionamento:
    def __init__(self, total_vagas=10): # diz que como valor padrão Estacionamento tem 10 vagas
        self.vagas = [Vaga(i+1) for i in range(total_vagas)] # está dizendo que Estacionamento tem uma lista de vagas que vai de 1 a 10
        self.historico = [] # lista vazia para guardar o histórico de carros estacionados
        
    def estacionar(self, veiculo, numero_vaga):
        vaga = self.vagas[numero_vaga - 1] # quando a função estacionar é chamada, vagas fica com menos uma vaga (foi ocupada)
        vaga.ocupar(veiculo) 
        self.historico.append({"acao": "entrada", "placa": veiculo.placa}) # a lista histórico recebe um dicionário com a ação de um determinado veículo identificado pela placa
        
    def retirar(self, numero_vaga, horas):
        vaga = self.vagas[numero_vaga - 1] # Se a vaga está sendo desocupada pq está retirando um número de vaga?
        veiculo = vaga.liberar() # puxa o método liberar() da classe vaga
        tarifa = veiculo.calcular_tarifa(horas)  # puxa o método calcular_tarifa() das classes carro, moto ou caminhão dependendo de qual for o tipo. Veículo é a superclasse. Como tarifa consegue saber de qual tipo de veículo puxar?
        self.historico.append({
            "acao": "saida",
            "placa": veiculo.placa,
            "valor": tarifa
        })
        return tarifa
        
    def relatorio(self):
        ocupadas = sum(1 for v in self.vagas if v.ocupada) # isso aqui eu não tenho a menor ideia
        livres = len(self.vagas) - ocupadas # também não tenho a menor ideia
        return {"ocupadas": ocupadas, "livres": livres} # retorna a quantidade de vagas livres e ocupadas
    def salvar_historico(self, arquivo="historico.json"):
        with open(arquivo, "w") as f:
            json.dump(self.historico, f, indent=4)
