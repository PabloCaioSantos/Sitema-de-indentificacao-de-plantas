from domain.chave_dicatomica import ChaveDicotomica, NoDecisao, Opcao, Resultado

class IdentificacaoService:
	def __init__(self, chave_dicotomica: ChaveDicotomica):
		self.chave_dicotomica = chave_dicotomica
		self.no_atual = chave_dicotomica.iniciar()

	def avancar(self, indice_opcao):
		"""
		Avança para o próximo nó ou resultado, conforme a opção escolhida.
		"""
		opcao = self.no_atual.escolher_opcao(indice_opcao)
		if opcao:
			if opcao.direciona():
				self.no_atual = opcao.direciona()
				return 'no', self.no_atual
			elif opcao.identifica():
				return 'resultado', opcao.identifica()
		return None, None

	def reiniciar(self):
		self.no_atual = self.chave_dicotomica.iniciar()
