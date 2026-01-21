import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/..')
from utils.carregador_dados_regionais import carregar_chave_dicotomica, carregar_especies, carregar_localidades
from services.identificacao_service import IdentificacaoService
from domain.chave_dicatomica import ChaveDicotomica, NoDecisao, Opcao, Resultado

def main():
	# Carregar dados da chave dicotômica
	chave_data = carregar_chave_dicotomica('chave_caatinga_vale_curu.json')

	# Transformar dados em objetos do domínio
	# Criação dos nós
	nos = {}
	for no in chave_data['nos']:
		opcoes = []
		for opc in no['opcoes']:
			opcoes.append(Opcao(
				id=opc['id'],
				descricao=opc['descricao'],
				criterio_morfologico=opc['criterio_morfologico'],
				proximo_no=opc.get('proximo_no'),
				resultado=opc.get('resultado')
			))
		nos[no['id']] = NoDecisao(
			id=no['id'],
			pergunta=no['pergunta'],
			nivel=no['nivel'],
			opcoes=opcoes
		)

	# Criação dos resultados
	resultados = {}
	for res in chave_data['resultados']:
		resultados[res['id']] = Resultado(
			nome_cientifico=res['nome_cientifico'],
			nome_popular=res['nome_popular'],
			descricao=res['descricao']
		)

	# Ajustar referências das opções para objetos
	for no in nos.values():
		for opc in no.opcoes:
			if opc.proximo_no:
				opc.proximo_no = nos.get(opc.proximo_no)
			if opc.resultado:
				opc.resultado = resultados.get(opc.resultado)

	chave = ChaveDicotomica(
		id=chave_data['id'],
		nome=chave_data['nome'],
		descricao=chave_data['descricao'],
		no_inicial=nos[chave_data['no_inicial']]
	)
	identificador = IdentificacaoService(chave)

	print('Sistema de Identificação de Plantas - Vale do Curu')
	print('---')
	while True:
		no = identificador.no_atual
		print(f'Pergunta: {no.pergunta}')
		for i, opcao in enumerate(no.opcoes):
			print(f'{i+1} - {opcao.descricao} ({opcao.criterio_morfologico})')
		try:
			escolha = int(input('Escolha a opção: ')) - 1
			if escolha < 0 or escolha >= len(no.opcoes):
				print('Opção inválida. Tente novamente.')
				continue
		except ValueError:
			print('Digite um número válido.')
			continue
		tipo, resultado = identificador.avancar(escolha)
		if tipo == 'resultado':
			print(f'\nPlanta identificada: {resultado.nome_cientifico} ({resultado.nome_popular})')
			print(f'Descrição: {resultado.descricao}')
			break

if __name__ == '__main__':
	main()
