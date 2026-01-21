def especie_existe(especies, nome_cientifico):
	"""
	Verifica se a espécie existe na lista de espécies regionais.
	"""
	return any(e['nome_cientifico'].lower() == nome_cientifico.lower() for e in especies)

def municipio_existe(municipios, nome_municipio):
	"""
	Verifica se o município existe na lista de municípios do Vale do Curu.
	"""
	return any(m['nome'].lower() == nome_municipio.lower() for m in municipios)

def especie_pertence_regiao(especie, regiao, especies_regiao):
	"""
	Verifica se a espécie está registrada para a região informada.
	"""
	# Aqui pode-se implementar lógica mais avançada se houver dados de associação espécie-região
	return especie['nome_cientifico'] in [e['nome_cientifico'] for e in especies_regiao]

def validar_dados_especie(especie):
	"""
	Valida se os campos obrigatórios da espécie estão presentes.
	"""
	obrigatorios = ['nome_cientifico', 'nome_popular', 'epitetos', 'status_conservacao']
	return all(campo in especie for campo in obrigatorios)
