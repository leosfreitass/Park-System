import json
from datetime import datetime

from model.vaga import Vaga


class Estacionamento:
    def __init__(self, total_vagas=10):
        self._vagas = [Vaga(i + 1) for i in range(total_vagas)]  # composição
        self._historico = []

    def _obter_vaga(self, numero_vaga):
        if numero_vaga < 1 or numero_vaga > len(self._vagas):
            raise ValueError(
                f"A vaga {numero_vaga} não existe. Use de 1 a {len(self._vagas)}."
            )
        return self._vagas[numero_vaga - 1]

    def estacionar(self, veiculo, numero_vaga):
        if self.buscar_por_placa(veiculo.placa) is not None:
            raise ValueError(f"O veículo {veiculo.placa} já está estacionado.")
        vaga = self._obter_vaga(numero_vaga)
        vaga.ocupar(veiculo)
        self._historico.append({
            "acao": "entrada",
            "placa": veiculo.placa,
            "tipo_veiculo": type(veiculo).__name__,
            "cliente": veiculo.cliente.nome,
            "tipo_cliente": type(veiculo.cliente).__name__,
            "vaga": numero_vaga,
            "horario": datetime.now().isoformat(timespec="seconds"),
        })

    def retirar(self, numero_vaga, horas):
        vaga = self._obter_vaga(numero_vaga)
        veiculo = vaga.liberar()
        # polimorfismo 1: cada tipo de veículo calcula a sua tarifa
        tarifa = veiculo.calcular_tarifa(horas)
        # polimorfismo 2: cada tipo de cliente aplica o seu desconto
        valor_pago = veiculo.cliente.calcular_desconto(tarifa)
        self._historico.append({
            "acao": "saida",
            "placa": veiculo.placa,
            "tipo_veiculo": type(veiculo).__name__,
            "cliente": veiculo.cliente.nome,
            "tipo_cliente": type(veiculo.cliente).__name__,
            "tarifa": tarifa,
            "valor_pago": valor_pago,
            "horario": datetime.now().isoformat(timespec="seconds"),
        })
        return {
            "placa": veiculo.placa,
            "cliente": veiculo.cliente.nome,
            "tipo_cliente": type(veiculo.cliente).__name__,
            "tarifa": tarifa,
            "valor_pago": valor_pago,
        }

    def buscar_por_placa(self, placa):
        # Devolve a vaga onde o veículo está, ou None se não estiver.
        for vaga in self._vagas:
            if vaga.ocupada and vaga.veiculo.placa.lower() == placa.lower():
                return vaga
        return None

    def relatorio(self):
        ocupadas = sum(1 for v in self._vagas if v.ocupada)
        livres = len(self._vagas) - ocupadas
        faturamento = sum(
            r["valor_pago"] for r in self._historico if r["acao"] == "saida"
        )
        return {"ocupadas": ocupadas, "livres": livres, "faturamento": faturamento}

    def salvar_historico(self, arquivo="historico.json"):
        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump(self._historico, f, indent=4, ensure_ascii=False)
