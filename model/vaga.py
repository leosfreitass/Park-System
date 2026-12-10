class Vaga:
    """Uma vaga física: só sabe se está ocupada e por qual veículo."""

    def __init__(self, numero):
        self.__numero = numero
        self.__ocupada = False
        self.__veiculo = None  # vaga vazia
# Define os atributos da classe vaga, o que ela precisa pra funcionar. Mas de onde está vindo veículo? Veiculo é recebido por atributo? Não deveria ser uma instância da classe Veiculo?


    @property # porque essa função virou property?
    def numero(self):
        return self.__numero

    @property # porque essa função virou property?
    def ocupada(self):
        return self.__ocupada

    @property # porque essa função virou property? Pq existe uma função pra veículo
    def veiculo(self):
        return self.__veiculo

    def ocupar(self, veiculo):
        if self.__ocupada:
            raise ValueError(f"A vaga {self.__numero} já está ocupada.")
        # no Python, não precisa escrever algo como if ocupada = True 
        self.__veiculo = veiculo # Quando vaga passa a ter valor True, o método ocupar recebe qual veículo está ocupando como parâmetro. Mas então pq na definição de vaga digo que ela recebe veiculo como atributo?
        self.__ocupada = True # se a vaga não está ocupada, ela recebe True pra indicar que ela foi ocupada em tempo de execução.
            

    def liberar(self):
        if not self.__ocupada:
            raise ValueError(f"A vaga {self.__numero} já está livre.")
        veiculo = self.__veiculo  #  O que isso está fazendo, está tirando o valor do veículo e substituindo por None? - guarda antes de esvaziar
        self.__veiculo = None # está dizendo que self.veiculo recebe None e depois retorna o valor da função?
        self.__ocupada = False
        return veiculo
