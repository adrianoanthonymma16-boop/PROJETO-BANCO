class Usuario:
    
    def __init__(self, nome, cpf, senha):
        self.nome = nome
        self.cpf = cpf
        self.senha = senha 
    
    @property
    def senha(self):
        return "******"
    
    @senha.setter
    def senha(self, nova_senha):
        if not nova_senha or len(nova_senha) < 6:
            raise ValueError("Senha inválida. Deve ter pelo menos 6 caracteres.")
        self._senha = nova_senha

    def verificar_senha(self, senha_digitada):
        """Método essencial para o  sistema de login funcionar!
        Como a propriedade 'senha' só retorna '******', o  main.py 
        vai usar essa função para testar se a senha digitada bate com a real.
        """
        return self._senha == senha_digitada