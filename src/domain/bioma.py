class Bioma:
    def __init__(self, nome, descricao, regiao=None):
        self.nome = nome
        self.descricao = descricao
        self.regiao = regiao

    def localizado_em(self):
        return self.regiao
