import json
import os

# pasta "dados" na raiz do projeto, independente de onde o programa é executado
PASTA_DADOS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados")


class JsonRepository:
    """Base dos repositórios: a única classe que sabe ler e gravar arquivos JSON."""

    def __init__(self, arquivo):
        self._arquivo = arquivo

    def _ler(self):
        if not os.path.exists(self._arquivo):
            return []  # primeira execução: ainda não há nada salvo
        try:
            with open(self._arquivo, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            raise ValueError(f"O arquivo {self._arquivo} está corrompido.")

    def _gravar(self, dados):
        pasta = os.path.dirname(self._arquivo)
        if pasta:
            os.makedirs(pasta, exist_ok=True)
        with open(self._arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)
