from datetime import datetime

from model.vaga import Vaga


class Estacionamento:
    """Regras do estacionamento: vagas, entrada, saída, cobrança e relatório.

    Não sabe nada de arquivos: quem salva o histórico é o repository.
    """

    def __init__(self, total_vagas=10, historico=None):
        self.__vagas = [Vaga(i + 1) for i in range(total_vagas)]  # composição
        self.__historico = list(historico) if historico else []

    @property
    def historico(self):
        return list(self.__historico)  # cópia: quem lê não consegue alterar o original

    def _obter_vaga(self, numero_vaga):
        if numero_vaga < 1 or numero_vaga > len(self.__vagas):
            raise ValueError(
                f"A vaga {numero_vaga} não existe. Use de 1 a {len(self.__vagas)}."
            )
        return self.__vagas[numero_vaga - 1]

    def estacionar(self, veiculo, numero_vaga):
        if self.buscar_por_placa(veiculo.placa) is not None:
            raise ValueError(f"O veículo {veiculo.placa} já está estacionado.")
        vaga = self._obter_vaga(numero_vaga)
        vaga.ocupar(veiculo)
        self.__historico.append({
            "acao": "entrada",
            "placa": veiculo.placa,
            "tipo_veiculo": type(veiculo).__name__,
            "cliente": veiculo.cliente.nome,
            "tipo_cliente": type(veiculo.cliente).__name__,
            "vaga": numero_vaga,
            "horario": datetime.now().isoformat(timespec="seconds"),
        })

    def retirar(self, numero_vaga, horas):
        # valida antes de liberar a vaga: entrada inválida não pode tirar o carro
        if horas < 0:
            raise ValueError("As horas estacionadas não podem ser negativas.")
        vaga = self._obter_vaga(numero_vaga)
        veiculo = vaga.liberar()
        # polimorfismo 1: cada tipo de veículo calcula a sua tarifa
        tarifa = veiculo.calcular_tarifa(horas)
        # polimorfismo 2: cada tipo de cliente aplica o seu desconto
        valor_pago = veiculo.cliente.calcular_desconto(tarifa)
        self.__historico.append({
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
        for vaga in self.__vagas:
            if vaga.ocupada and vaga.veiculo.placa.lower() == placa.lower():
                return vaga
        return None

    def relatorio(self):
        ocupadas = sum(1 for v in self.__vagas if v.ocupada)
        livres = len(self.__vagas) - ocupadas
        faturamento = sum(
            r["valor_pago"] for r in self.__historico if r["acao"] == "saida"
        )
        return {"ocupadas": ocupadas, "livres": livres, "faturamento": faturamento}
