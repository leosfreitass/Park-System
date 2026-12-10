from model.caminhao import Caminhao
from model.carro import Carro
from model.cliente_comum import ClienteComum
from model.cliente_mensalista import ClienteMensalista
from model.cliente_vip import ClienteVip
from model.estacionamento import Estacionamento
from model.moto import Moto

# Para criar um novo tipo, basta criar a classe e acrescentar uma linha aqui.
# ISSO É UMA CONSTANTE QUE É UM DICIONÁRIO? QUE A CHAVE GUARDA O VALOR QUE É UMA INSTANCIAÇÃO DA CLASSE RESPECTIVA A CHAVE QUE SERÁ USADA?
TIPOS_VEICULO = {"carro": Carro, "moto": Moto, "caminhao": Caminhao}
TIPOS_CLIENTE = {
    "comum": ClienteComum,
    "vip": ClienteVip,
    "mensalista": ClienteMensalista,
}


class Controller:
    def __init__(self):
        self._estacionamento = Estacionamento()
        self._clientes = {}  # controller tem atributo restrito _clientes que é um dicionário

    # FUNÇÃO NOVA
    def cadastrar_cliente(self, nome, tipo):
        classe = TIPOS_CLIENTE.get(tipo)
        if classe is None:
            raise ValueError("Tipo de cliente inválido. Use: comum, vip ou mensalista.")
        if not nome.strip():
            raise ValueError("O nome do cliente não pode ser vazio.")
        if nome.lower() in self._clientes:
            raise ValueError(f"O cliente {nome} já está cadastrado.")
        cliente = classe(nome)
        self._clientes[nome.lower()] = cliente
        return cliente

    # MODIFICADA
    def estacionar_veiculo(self, tipo, placa, modelo, vaga, nome_cliente):
        classe = TIPOS_VEICULO.get(tipo)
        if classe is None:
            raise ValueError("Tipo de veículo inválido. Use: carro, moto ou caminhao.")
        cliente = self._clientes.get(nome_cliente.lower())
        if cliente is None:
            raise ValueError(f"O cliente {nome_cliente} não está cadastrado.")
        veiculo = classe(placa, modelo, cliente)
        self._estacionamento.estacionar(veiculo, vaga)

    def retirar_veiculo(self, vaga, horas):
        return self._estacionamento.retirar(vaga, horas)

    # FUNÇÃO NOVA
    def buscar_por_placa(self, placa): # FUNÇÃO NOVA
        vaga = self._estacionamento.buscar_por_placa(placa)
        if vaga is None:
            return None
        veiculo = vaga.veiculo
        return {
            "vaga": vaga.numero,
            "placa": veiculo.placa,
            "modelo": veiculo.modelo,
            "cliente": veiculo.cliente.nome,
            "tipo_cliente": type(veiculo.cliente).__name__,
        }

    def relatorio(self):
        return self._estacionamento.relatorio()

    def salvar(self):
        self._estacionamento.salvar_historico()
