import os

from repository.json_repository import JsonRepository, PASTA_DADOS


class ClienteRepository(JsonRepository):
    def __init__(self, arquivo=None):
        super().__init__(arquivo or os.path.join(PASTA_DADOS, "clientes.json"))

    def salvar(self, clientes):
        self._gravar([{"nome": c.nome, "tipo": c.TIPO} for c in clientes])

    def carregar(self):
        return self._ler()
