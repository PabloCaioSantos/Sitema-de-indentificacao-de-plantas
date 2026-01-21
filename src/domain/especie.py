class Especie:
    def __init__(self, nome_cientifico, epitetos, status_conservacao, familia=None):
        self.nome_cientifico = nome_cientifico
        self.epitetos = epitetos
        self.status_conservacao = status_conservacao
        self.familia = familia

    def classificada_em(self):
        return self.familia
