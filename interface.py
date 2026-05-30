import utils
import servicos_bancarios

def menu_logado(usuario_logado):
    while True:
        try:
            opcao = int(input("""
========================
==== OPERAÇÕES BANCO ====
========================
1. Ver Saldo
2. Depositar
3. Sacar
4. Transferir
0. Sair da Conta
>>> """))
        except ValueError:
            utils.menssagem_erro()
            continue

        if opcao == 0:
            utils.adeus(usuario_logado.user_obj.nome)
            break
        
        match opcao:
            case 1:
                extrato = servicos_bancarios.extrato(usuario_logado)
                print(extrato)
            
            case 2:
                try:
                    valor_deposito = float(input("Digite o valor a ser depositado: "))
                except ValueError:
                    utils.menssagem_erro()
                    continue

                sucesso_deposito = servicos_bancarios.depositar(usuario_logado, valor_deposito)
                if sucesso_deposito is False:
                    utils.menssagem_erro()
                    continue

                # Exibe o extrato atualizado (assumindo que a função retorna a string do extrato)
                print(servicos_bancarios.extrato(usuario_logado))
            
            case 3:
                try:
                    valor_saque = float(input("Digite o valor que deseja sacar: "))
                except ValueError:
                    utils.menssagem_erro()
                    continue

                sucesso_saque = servicos_bancarios.sacar(usuario_logado, valor_saque)
                if sucesso_saque is False:
                    utils.menssagem_erro()
                    continue

                print(servicos_bancarios.extrato(usuario_logado))
            
            case 4:
                destinatario = input("Digite o cpf do destinatario: ")

                destinatario = utils.validar_e_limpar_cpf(destinatario)
            
                if destinatario is None:
                    utils.menssagem_erro()
                    continue

                valor_transferencia = float(input("Digite o valor da transferencia:"))
                
                transferencia = servicos_bancarios.transferir(usuario_logado, destinatario, valor_transferencia)

                if transferencia is False:
                    utils.menssagem_erro()
                    continue
                

            case _:
                utils.menssagem_erro()