from user import Usuario
from conta import Conta
from modulo_container import ClienteCompleto
import utils
from interface import menu_logado
DATA_BASE = {}

print("""
========================
=====BANCO AMÉRICAS=====
========================
BEM-VINDO""")

while True:
    try:
        menu = int(input("""
1. para cadastrar usuario
2. para login
0. para sair
>>> """) )
    except ValueError:
        utils.menssagem_erro()
        continue
    
    match menu:

        case 1:
            nome = input("Digite seu nome de usuário: ")

            cpf = input("Digite seu cpf: ")
            cpf = utils.validar_e_limpar_cpf(cpf)
            
            if cpf is None:
                utils.menssagem_erro()
                continue

            senha = input("Digite sua senha: ")

            if not nome or not senha:
                utils.menssagem_erro()
                continue

            # Protegendo contra o ValueError caso a senha tenha menos de 6 caracteres
            try:
                DATA_BASE[cpf] = ClienteCompleto (
                    user_obj = Usuario(nome, cpf, senha),
                    cont_obj= Conta()
                )
            except ValueError as e:
                print(f"Erro no cadastro: {e}")
                continue

            usuario_logado = DATA_BASE[cpf]
            utils.bem_vindo(usuario_logado.user_obj.nome)
            menu_logado(usuario_logado)
            usuario_logado = None

            

        case 2:
            usuario_logado = None
            cpf = input("Digite seu cpf: ")
            
            cpf = utils.validar_e_limpar_cpf(cpf)
            
            if cpf is None:
                utils.menssagem_erro()
                continue
            
            senha = input("Digite sua senha: ")

            if not senha or not cpf:
                utils.menssagem_erro()
                continue

            if cpf in DATA_BASE:
                if DATA_BASE[cpf].user_obj.verificar_senha(senha):
                    usuario_logado = DATA_BASE[cpf]
            
            if usuario_logado:
                utils.bem_vindo(usuario_logado.user_obj.nome)
                menu_logado(usuario_logado)
                usuario_logado = None
            else:
                utils.menssagem_erro()
        
        case 0:
            utils.adeus()
            break

        case _:
            utils.menssagem_erro()
            continue

