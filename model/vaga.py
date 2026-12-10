class Vaga:
    def __init__(self, numero):
        self.numero = numero
        self.ocupada = False 
        self.veiculo = None
# Define os atributos da classe vaga, o que ela precisa pra funcionar. Mas de onde está vindo veículo? Veiculo é recebido por atributo? Não deveria ser uma instância da classe Veiculo?

    def ocupar(self, veiculo):
        if self.ocupada:
            raise ValueError(f"A vaga {self.numero} já está ocupada. ")
            # no Python, não precisa escrever algo como if ocupada = True ...
        self.veiculo = veiculo # Quando vaga passa a ter valor True, o método ocupar recebe qual veículo está ocupando como parâmetro. Mas então pq na definição de vaga digo que ela recebe veiculo como atributo?
        self.ocupada = True # se a vaga não está ocupada, ela recebe True pra indicar que ela foi ocupada em tempo de execução.
    
    
    def liberar(self):
        if not self.ocupada:
            raise ValueError(f"A vaga {self.numero} já está livre.")
        veiculo = self.veiculo # O que isso está fazendo, está tirando o valor do veículo e substituindo por None?
        self.veiculo = None # está dizendo que self.veiculo recebe None e depois retorna o valor da função?
        self.ocupada = False
        return veiculo
