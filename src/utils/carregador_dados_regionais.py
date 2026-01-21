import json
import os

from domain.chave_dicatomica import ChaveDicotomica, NoDecisao, Opcao, Resultado
from domain.planta import Planta
from domain.especie import Especie
from domain.familia import FamiliaBotanica
from domain.bioma import Bioma
from domain.regiao import Regiao

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data')

def carregar_json(path):
	with open(path, encoding='utf-8') as f:
		return json.load(f)

def carregar_chave_dicotomica(nome_arquivo):
	dados = carregar_json(os.path.join(DATA_PATH, 'chave', nome_arquivo))
	# Aqui você pode transformar os dados em objetos ChaveDicotomica, NoDecisao, Opcao, Resultado
	return dados

def carregar_especies(nome_arquivo):
	dados = carregar_json(os.path.join(DATA_PATH, 'especie', nome_arquivo))
	# Transformar em objetos Especie
	return dados

def carregar_localidades(nome_arquivo):
	dados = carregar_json(os.path.join(DATA_PATH, 'localidades', nome_arquivo))
	# Transformar em objetos Regiao
	return dados

def validar_dados_regionais(dados, campos_obrigatorios):
	for item in dados:
		for campo in campos_obrigatorios:
			if campo not in item:
				return False
	return True
