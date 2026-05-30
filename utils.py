
def menssagem_erro():
    print("Dados inválidos digitados, tente novamente!")

def bem_vindo(nome):
    print(f"Bem-vindo {nome.title()}")

def adeus(valor = None):
    if valor == None:
        print("Encerrando aplicação")
    if valor is not None:
        print(f"Adeus {valor.title()}, obrigado por usar nosso banco")

def validar_e_limpar_cpf(cpf_bruto):
    # 1. Limpeza: Cria uma string apenas com os números
    cpf_limpo = ""
    for caractere in cpf_bruto:
        if caractere.isdigit():
            cpf_limpo += caractere

    # 2. Checagem de Tamanho
    if len(cpf_limpo) != 11:
        print("Erro: O CPF deve conter exatamente 11 dígitos numéricos.")
        return None

    # 3. Checagem de Repetição
    if cpf_limpo == cpf_limpo[0] * 11:
        print("Erro: CPF inválido (sequência repetida).")
        return None

    # Se tudo estiver correto, retorna a string limpa!
    return cpf_limpo    