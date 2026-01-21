class ChaveDicotomica:
    def __init__(self, id, nome, descricao, no_inicial):
        self.id = id
        self.nome = nome
        self.descricao = descricao
        self.no_inicial = no_inicial

    def iniciar(self):
        return self.no_inicial

class NoDecisao:
    def __init__(self, id, pergunta, nivel, opcoes=None):
        self.id = id
        self.pergunta = pergunta
        self.nivel = nivel
        self.opcoes = opcoes if opcoes else []

    def escolher_opcao(self, indice):
        if 0 <= indice < len(self.opcoes):
            return self.opcoes[indice]
        return None

class Opcao:
    def __init__(self, id, descricao, criterio_morfologico, proximo_no=None, resultado=None):
        self.id = id
        self.descricao = descricao
        self.criterio_morfologico = criterio_morfologico
        self.proximo_no = proximo_no
        self.resultado = resultado

    def direciona(self):
        return self.proximo_no

    def identifica(self):
        return self.resultado

class Resultado:
    def __init__(self, nome_cientifico, nome_popular, descricao, planta=None):
        self.nome_cientifico = nome_cientifico
        self.nome_popular = nome_popular
        self.descricao = descricao
        self.planta = planta

    def representa(self):
        return self.planta
