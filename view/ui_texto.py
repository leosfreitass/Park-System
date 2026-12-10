from controller.controller import Controller


def ler_inteiro(texto):
    try:
        return int(input(texto))
    except ValueError:
        raise ValueError("Digite um número inteiro.")


def menu():
    ctrl = Controller()

    while True:
        print("\n--- Sistema de Estacionamento ---")
        print("1. Cadastrar cliente")
        print("2. Estacionar veículo")
        print("3. Retirar veículo")
        print("4. Relatório")
        print("5. Buscar veículo por placa")
        print("6. Sair")
        opcao = input("Escolha: ")

        try:
            if opcao == "1":
                nome = input("Nome do cliente: ")
                tipo = input(f"Tipo ({'/'.join(ctrl.tipos_cliente())}): ").lower()
                cliente = ctrl.cadastrar_cliente(nome, tipo)
                print(f"Cliente {cliente.nome} cadastrado como {tipo}.")

            elif opcao == "2":
                tipo = input(f"Tipo do veículo ({'/'.join(ctrl.tipos_veiculo())}): ").lower()
                placa = input("Placa: ")
                modelo = input("Modelo: ")
                nome_cliente = input("Nome do cliente (já cadastrado): ")
                vaga = ler_inteiro("Número da vaga: ")
                ctrl.estacionar_veiculo(tipo, placa, modelo, vaga, nome_cliente)
                print(f"Veículo {placa} estacionado na vaga {vaga}.")

            elif opcao == "3":
                vaga = ler_inteiro("Número da vaga: ")
                horas = ler_inteiro("Horas estacionado: ")
                r = ctrl.retirar_veiculo(vaga, horas) # pq a saída de returar_veículo é um dicionário?
                print(f"\nVeículo {r['placa']} retirado.")
                print(f"Cliente: {r['cliente']} ({r['tipo_cliente']})")
                print(f"Tarifa calculada: R$ {r['tarifa']:.2f}")
                print(f"Valor a pagar: R$ {r['valor_pago']:.2f}")
                print("Pagamento processado.")

            elif opcao == "4":
                rel = ctrl.relatorio()
                print(f"Vagas ocupadas: {rel['ocupadas']}, Vagas livres: {rel['livres']}")
                print(f"Faturamento total: R$ {rel['faturamento']:.2f}")

            elif opcao == "5":
                placa = input("Placa: ")
                achado = ctrl.buscar_por_placa(placa)
                if achado is None:
                    print("Veículo não encontrado no estacionamento.")
                else:
                    print(
                        f"Placa {achado['placa']} ({achado['modelo']}) na vaga "
                        f"{achado['vaga']}. Cliente: {achado['cliente']} "
                        f"({achado['tipo_cliente']})."
                    )

            elif opcao == "6":
                ctrl.salvar()
                print("Saindo... Histórico salvo.")
                break

            else:
                print("Opção inválida.")
        except ValueError as e:
            print(e)
