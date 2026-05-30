
def depositar(usuario, valor):
    if not isinstance(valor, (int, float)):
        print("Erro: O valor do depósito precisa ser numérico.")
        return False

    if valor <= 0:
        print("Erro: O valor do depósito deve ser maior que zero.")
        return False
        
    LIMITE_MAX_DEPOSITO = 10000.0
    if valor > LIMITE_MAX_DEPOSITO:
        print(f"Erro: O limite máximo por depósito é de R$ {LIMITE_MAX_DEPOSITO:.2f}")
        return False

    if not hasattr(usuario, 'cont_obj') or usuario.cont_obj is None:
        print("Erro: Conta vinculada ao usuário não encontrada.")
        return False

    usuario.cont_obj.saldo += valor
    print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
    return True
    


def transferir (remetente, destinatario, valor):

    from main import DATA_BASE


    if destinatario in DATA_BASE:
        destinatario = DATA_BASE[destinatario]
    else:
        print("Erro : destinatário não encontrado")
        return False
    
    if not valor:
        print("Erro: o valor não pode ser vazio")
        return False

    if not isinstance(valor, (int, float)):
        print("Erro: O valor da transferência precisa ser numérico.")
        return False
    
    if valor <= 0:
        print("Erro: O valor da transferência deve ser maior que zero.")
        return False
    
    if valor > remetente.cont_obj.saldo:
        print("Erro: Você não tem saldo suficiente para realizar a transação.")
        return False
    
    destinatario.cont_obj.saldo += valor
    remetente.cont_obj.saldo -= valor

    print(f"Você transferiu R${valor:.2f} para {destinatario.user_obj.nome.title()}\nSeu saldo atual é de R${remetente.cont_obj.saldo:.2f}")
    return True
    
def sacar(usuario, valor):
    if not isinstance(valor, (int, float)):
        print("Erro: O valor do saque precisa ser numérico.")
        return False

    if valor <= 0:
        print("Erro: O valor do saque deve ser maior que zero.")
        return False
    
    if valor > usuario.cont_obj.saldo:
        print("Erro: Você não tem saldo suficiente para realizar a transação.")
        return False
    
    LIMITE_MAX_SAQUE = 10000.0
    if valor > LIMITE_MAX_SAQUE:
        print(f"Erro: O limite máximo por saque é de R$ {LIMITE_MAX_SAQUE:.2f}")
        return False

    if not hasattr(usuario, 'cont_obj') or usuario.cont_obj is None:
        print("Erro: Conta vinculada ao usuário não encontrada.")
        return False

    usuario.cont_obj.saldo -= valor
    print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
    return True

def extrato(usuario):
    return (f"Seu saldo é de R${usuario.cont_obj.saldo:.2f}")