from model.caminhao import Caminhao
from model.carro import Carro
from model.cliente_comum import ClienteComum
from model.cliente_mensalista import ClienteMensalista
from model.cliente_vip import ClienteVip
from model.estacionamento import Estacionamento
from model.moto import Moto
from repository.cliente_repository import ClienteRepository
from repository.historico_repository import HistoricoRepository


# ÚNICO ponto de extensão dos tipos: para criar um novo tipo de cliente basta
# criar a classe (com seu TIPO) e acrescentá-la nesta tupla. A view, as
# mensagens de erro e a persistência se adaptam sozinhas.
# Para criar um novo tipo, basta criar a classe e acrescentar uma linha aqui.
CLASSES_CLIENTE = (ClienteComum, ClienteVip, ClienteMensalista)
TIPOS_CLIENTE = {classe.TIPO: classe for classe in CLASSES_CLIENTE}
# ISSO É UMA CONSTANTE QUE É UM DICIONÁRIO? QUE A CHAVE GUARDA O VALOR QUE É UMA INSTANCIAÇÃO DA CLASSE RESPECTIVA A CHAVE QUE SERÁ USADA?

# dicionário: a chave (texto digitado) aponta para a CLASSE; só será
# instanciada (com parênteses) quando o veículo for criado.
TIPOS_VEICULO = {"carro": Carro, "moto": Moto, "caminhao": Caminhao}


class Controller:
    def __init__(self, historico_repo=None, cliente_repo=None):
        # repositórios podem ser injetados (útil em testes); por padrão, JSON
        self.__historico_repo = historico_repo or HistoricoRepository()
        self.__cliente_repo = cliente_repo or ClienteRepository()
        self.__estacionamento = Estacionamento(historico=self.__historico_repo.carregar())
        self.__clientes = self._carregar_clientes()  # nome em minúsculas -> Cliente

    def _carregar_clientes(self):
        clientes = {}
        for item in self.__cliente_repo.carregar():
            classe = TIPOS_CLIENTE.get(item["tipo"])
            if classe is not None:
                clientes[item["nome"].lower()] = classe(item["nome"])
        return clientes

    def tipos_cliente(self):
        return list(TIPOS_CLIENTE)

    def tipos_veiculo(self):
        return list(TIPOS_VEICULO)

    def cadastrar_cliente(self, nome, tipo):
        classe = TIPOS_CLIENTE.get(tipo)
        if classe is None:
            raise ValueError(
                f"Tipo de cliente inválido. Use: {', '.join(TIPOS_CLIENTE)}."
            )
        cliente = classe(nome)  # a validação do nome acontece dentro de Cliente
        if cliente.nome.lower() in self.__clientes:
            raise ValueError(f"O cliente {cliente.nome} já está cadastrado.")
        self.__clientes[cliente.nome.lower()] = cliente
        self.__cliente_repo.salvar(self.__clientes.values())
        return cliente

    def estacionar_veiculo(self, tipo, placa, modelo, vaga, nome_cliente):
        classe = TIPOS_VEICULO.get(tipo)
        if classe is None:
            raise ValueError(
                f"Tipo de veículo inválido. Use: {', '.join(TIPOS_VEICULO)}."
            )
        cliente = self.__clientes.get(nome_cliente.strip().lower())
        if cliente is None:
            raise ValueError(f"O cliente {nome_cliente} não está cadastrado.")
        veiculo = classe(placa, modelo, cliente)
        self.__estacionamento.estacionar(veiculo, vaga)

    def retirar_veiculo(self, vaga, horas):
        return self.__estacionamento.retirar(vaga, horas)

    def buscar_por_placa(self, placa):
        vaga = self.__estacionamento.buscar_por_placa(placa)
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
        return self.__estacionamento.relatorio()

    def salvar(self):
        self.__historico_repo.salvar(self.__estacionamento.historico)
        self.__cliente_repo.salvar(self.__clientes.values())
