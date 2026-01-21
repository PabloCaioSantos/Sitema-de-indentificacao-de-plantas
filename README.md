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

Este sistema é fruto de um trabalho final da disciplina de Programação Orientada a Objetos (POO), do curso de Análise e Desenvolvimento de Sistemas (ADS) da Universidade Federal do Ceará (UFC).

Funcionalidades principais:

- Identificação de plantas da região do Vale do Curu usando chave dicotômica.
- Navegação por perguntas e critérios morfológicos até o resultado.
- Consulta de espécies, famílias, biomas e regiões.
- Carregamento e validação dos dados regionais a partir de arquivos JSON.
