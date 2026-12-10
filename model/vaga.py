class Vaga:
    def __init__(self, numero):
        self.__numero = numero
        self.__ocupada = False
        self.__veiculo = None  # vaga vazia

    @property  
    def numero(self):
        return self.__numero

    @property 
    def ocupada(self):
        return self.__ocupada

    @property 
    def veiculo(self):
        return self.__veiculo

    def ocupar(self, veiculo):
        if self.__ocupada:
            raise ValueError(f"A vaga {self.__numero} já está ocupada.")
        # no Python, não precisa escrever algo como if ocupada = True 
        self.__veiculo = veiculo 
        self.__ocupada = True 
            

    def liberar(self):
        if not self.__ocupada:
            raise ValueError(f"A vaga {self.__numero} já está livre.")
        veiculo = self.__veiculo  
        self.__veiculo = None
        self.__ocupada = False
        return veiculo
