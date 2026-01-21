## Diagrama UML (Mermaid)

```mermaid
classDiagram
	ChaveDicotomica <|-- NoDecisao : inicia
	NoDecisao "1" o-- "2" Opcao : possui
	NoDecisao "1" --> "1" Opcao : direciona
	Opcao "1" --> "1" Resultado : identifica
	Resultado "1" --> "1" Planta : representa
	Planta "1" --> "1" Especie : pertence
	Planta "1" --> "1" Bioma : ocorre_em
	Planta "1" --> "1" Regiao : ocorre_em
	Especie "1" --> "1" FamiliaBotanica : classificada_em
	Bioma "1" --> "1" Regiao : localizado_em

	class ChaveDicotomica {
		id
		nome
		descricao
	}
	class NoDecisao {
		id
		pergunta
		nivel
	}
	class Opcao {
		id
		descricao
		criterio_morfologico
	}
	class Resultado {
		nome_cientifico
		nome_popular
		descricao
	}
	class Planta {
		habito
		porte
		caracteristicas_morfologicas
	}
	class Especie {
		nome_cientifico
		epitetos
		status_conservacao
	}
	class FamiliaBotanica {
		nome
		descricao
	}
	class Bioma {
		nome
		descricao
	}
	class Regiao {
		nome
		estado
		descricao
	}
```


## Sistema de Identificação de Plantas - Vale do Curu

Este sistema é fruto do trabalho final da disciplina de Programação Orientada a Objetos (POO), do curso de Análise e Desenvolvimento de Sistemas (ADS) da Universidade Federal do Ceará (UFC).

### Motivação e Contexto
A identificação de plantas nativas é fundamental para pesquisas ecológicas, conservação ambiental, educação e manejo sustentável. No Vale do Curu, a diversidade de espécies e a carência de materiais acessíveis dificultam o reconhecimento das plantas locais. Este sistema busca democratizar o acesso ao conhecimento botânico, utilizando tecnologia e ciência de dados.

### Objetivo
Facilitar a identificação de espécies vegetais do bioma Caatinga na região do Vale do Curu, utilizando uma chave dicotômica digital, baseada em perguntas morfológicas simples e acessíveis.

### Funcionalidades principais
- Identificação de 15 espécies nativas do Vale do Curu por meio de uma chave dicotômica expandida.
- Navegação interativa por perguntas e critérios morfológicos até o resultado.
- Consulta de espécies, famílias, biomas e regiões.
- Carregamento e validação dos dados regionais a partir de arquivos JSON.
- Estrutura modular e expansível para inclusão de novas espécies e regiões.
- Código limpo, orientado a objetos e pronto para integração com interfaces gráficas ou web.

### Como funciona
O usuário responde perguntas sobre características morfológicas da planta (ex: caule, folhas, flores, frutos, cheiro, etc). O sistema navega pela chave dicotômica, levando a um resultado de identificação com nome científico, nome popular e descrição.

#### Exemplo de fluxo da chave dicotômica:

```
Início
  |
  |-- O caule é suculento?
  |     |-- Sim --> Possui espinhos evidentes?
  |     |       |-- Sim  --> O caule é ramificado?
  |     |       |       |-- Sim  --> Xique-xique (Pilosocereus gounellei)
  |     |       |       |-- Não  --> Mandacaru (Cereus jamacaru)
  |     |       |-- Não  --> Macambira (Bromelia laciniosa)
  |
  |-- Não --> As folhas são compostas?
		  |-- Sim  --> Sabiá, Angico, Canafístula, Pau-ferro
		  |-- Não  --> Amburana, Ipês, Marmeleiro, Pereiro, Pinhão-bravo, Bom-nome, Juazeiro
```

### Exemplo de uso

Ao executar o sistema, o usuário verá perguntas como:

```
Sistema de Identificação de Plantas - Vale do Curu
---
Pergunta: O caule é suculento?
1 - Sim (Caule suculento)
2 - Não (Caule não suculento)
Escolha a opção: 1
Pergunta: Possui espinhos evidentes?
1 - Sim (Com espinhos)
2 - Não (Sem espinhos)
Escolha a opção: 1
Pergunta: O caule é ramificado?
1 - Sim (Caule ramificado)
2 - Não (Caule não ramificado)
Escolha a opção: 2

Planta identificada: Cereus jamacaru (Mandacaru)
Descrição: Cacto de caule suculento, não ramificado, com espinhos evidentes.
```

### Estrutura do Projeto

```
Sitema-de-indentificacao-de-plantas/
├── chave_dicatomica.py
├── README.md
├── requirements.txt
└── src/
	 ├── core/
	 │   ├── main.py           # Ponto de entrada do sistema
	 │   └── ...
	 ├── data/
	 │   ├── chave/            # Chaves dicotômicas em JSON
	 │   ├── especie/          # Espécies em JSON
	 │   └── localidades/      # Localidades em JSON
	 ├── domain/               # Classes de domínio (Planta, Espécie, etc)
	 ├── services/             # Serviços de identificação e validação
	 └── utils/                # Utilitários para carregamento de dados
```

### Como executar
1. Instale as dependências:
	```bash
	pip install -r requirements.txt
	```
2. Execute o sistema:
	```bash
	cd src
	python core/main.py
	```

### Possibilidades de Expansão
- Adição de novas espécies, biomas e localidades apenas editando os arquivos JSON.
- Integração com interface gráfica (GUI) ou web.
- Inclusão de imagens e ilustrações para facilitar a identificação.
- Exportação de relatórios de identificação.

### Diferenciais
- Chave dicotômica expandida para 15 espécies regionais.
- Estrutura de dados flexível e fácil de expandir.
- Código limpo, modular e orientado a objetos.
- Foco em acessibilidade e regionalização.




---
Desenvolvido por Pablo Caio Santos e equipe.
