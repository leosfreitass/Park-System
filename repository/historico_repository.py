import os

from repository.json_repository import JsonRepository, PASTA_DADOS


class HistoricoRepository(JsonRepository):
    """Persiste o histórico de entradas e saídas."""

    def __init__(self, arquivo=None):
        super().__init__(arquivo or os.path.join(PASTA_DADOS, "historico.json"))

    def salvar(self, historico):
        self._gravar(historico)

    def carregar(self):
        return self._ler()
