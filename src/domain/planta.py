class Planta:
    def __init__(self, habito, porte, caracteristicas_morfologicas, especie=None, bioma=None, regiao=None):
        self.habito = habito
        self.porte = porte
        self.caracteristicas_morfologicas = caracteristicas_morfologicas
        self.especie = especie
        self.bioma = bioma
        self.regiao = regiao

    def pertence(self):
        return self.especie

    def ocorre_em(self):
        return self.bioma, self.regiao
