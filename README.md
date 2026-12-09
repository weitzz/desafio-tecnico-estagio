# Desafio Técnico de Estágio — Extração de Dados e Classificação com Python

Projeto desenvolvido como exercício técnico para demonstrar o uso de Inteligência Artificial na extração de informações de textos, validação humana dos dados e implementação de regras de negócio em Python.

## Objetivo

Receber propostas de fornecedores descritas em linguagem natural e transformá-las em dados estruturados. Em seguida, um programa Python lê os dados validados e determina quais propostas atendem aos critérios definidos, ordenando as aprovadas.

O projeto demonstra um fluxo simples de trabalho com IA:

1. **Extração:** solicitar à IA os campos relevantes de cada proposta.
2. **Validação:** conferir os valores no texto de origem e registrar a referência de cada informação.
3. **Estruturação:** armazenar os dados conferidos em `propostas.json`.
4. **Processamento:** executar a classificação com Python, sem realizar chamadas à IA.

## Regras de negócio

Uma proposta só participa da classificação quando possui os três dados obrigatórios:

- Custo total em reais.
- Prazo de entrega em dias úteis.
- Quantidade de pessoas atendidas.

Entre as propostas completas, são aprovadas as que atendem simultaneamente a:

- Custo de até **R$ 3.000,00** (limite inclusivo).
- Entrega em até **5 dias úteis** (limite inclusivo).

As propostas aprovadas são ordenadas por:

1. Maior quantidade de pessoas atendidas.
2. Menor custo, em caso de empate.
3. Código da proposta em ordem alfabética, se ainda houver empate.

**Tratamento de dados ausentes:** quando um campo obrigatório não está informado, seu valor é `null` no JSON e a proposta fica fora da classificação.

**Custo zero:** zero é um valor válido e não deve ser confundido com ausência de informação.

## Estrutura do projeto

```text
desafio-tecnico-estagio/
├── README.md
├── propostas.json
├── classificar.py
└── registro.txt
```

| Arquivo | Descrição |
|---|---|
| `propostas.json` | Dados das sete propostas, com valores conferidos e trechos usados como fonte. |
| `classificar.py` | Programa Python que valida, classifica, ordena e imprime os motivos de exclusão. |
| `registro.txt` | Registro do prompt, extração, conferência dos dados e testes realizados. |
| `README.md` | Documentação do objetivo, das regras e da execução do projeto. |

## Tecnologias utilizadas

- Python 3
- JSON
- Inteligência Artificial generativa como apoio à extração inicial
- Validação manual e rastreabilidade dos dados

O programa de classificação utiliza apenas recursos da biblioteca padrão do Python. A execução não depende de API ou conexão com um serviço de IA.

## Como executar

Tenha o Python 3 instalado. Clone o repositório e entre na pasta do projeto:

```bash
git clone https://github.com/weitzz/desafio-tecnico-estagio.git
cd desafio-tecnico-estagio
```

Execute:

```bash
python classificar.py
```

No Windows, também é possível utilizar:

```bash
py classificar.py
```

O arquivo `propostas.json` deve permanecer na mesma pasta de `classificar.py`.

## Resultado esperado

Com os dados deste exercício, o programa apresenta:

### Propostas aprovadas

| Posição | Proposta | Custo | Prazo | Pessoas |
|---:|---|---:|---:|---:|
| 1º | A | R$ 2.400,00 | 4 dias úteis | 60 |
| 2º | B | R$ 2.500,00 | 3 dias úteis | 60 |
| 3º | F | R$ 3.000,00 | 5 dias úteis | 50 |
| 4º | G | R$ 0,00 | 5 dias úteis | 20 |

A proposta A fica à frente da B porque ambas atendem 60 pessoas, mas A tem o menor custo.

### Propostas fora da classificação

| Proposta | Motivo |
|---|---|
| C | Custo de R$ 3.100,00 acima do limite de R$ 3.000,00. |
| D | Prazo de entrega dos materiais não informado. |
| E | Prazo de 6 dias úteis acima do limite de 5 dias úteis. |

## Decisões importantes na validação

- **Proposta B:** havia uma versão preliminar e uma versão final. Foram utilizados somente os dados da versão final.
- **Proposta D:** a informação sobre o prazo de emissão/envio da nota fiscal não foi interpretada como prazo de entrega dos materiais. Como a entrega não estava definida, o prazo foi registrado como `null`.
- **Proposta F:** foi aprovada porque os limites de custo e prazo são inclusivos.
- **Proposta G:** foi aprovada porque o custo total igual a zero foi explicitamente informado.

## Organização do código

O programa separa as responsabilidades em funções:

- `carregar_propostas()`: lê o JSON.
- `avaliar_proposta()`: verifica dados ausentes e limites.
- `classificar_propostas()`: separa aprovadas e reprovadas e ordena as aprovadas.
- `formatar_reais()`: formata valores monetários no padrão brasileiro.
- `exibir_resultado()`: apresenta a classificação e os motivos de exclusão.
- `main()`: coordena a execução.

A ordenação usa uma chave com três critérios: `(-pessoas, custo_reais, id)`. O sinal negativo faz a quantidade de pessoas ser ordenada de forma decrescente; custo e identificador ficam em ordem crescente.

A verificação de ausência usa `is None`, evitando que o valor numérico `0` seja tratado como dado faltante.

## Testes realizados

Foram executados testes para verificar:

1. Custo exatamente igual a R$ 3.000,00 e prazo exatamente a 5 dias: aprovado.
2. Custo de R$ 3.001,00: reprovado por ultrapassar o limite.
3. Prazo igual a `None`: fora da classificação por dado ausente.
4. Custo igual a zero, com os demais dados dentro dos limites: aprovado.

Também foi executado o programa com as sete propostas do arquivo JSON, verificando a ordem final e os motivos das propostas excluídas.

## Aprendizados demonstrados

- Extração de dados de texto não estruturado com apoio de IA.
- Validação humana e rastreabilidade das informações.
- Leitura e manipulação de JSON em Python.
- Tratamento de valores ausentes (`None` / `null`).
- Implementação de regras de negócio e critérios de desempate.
- Separação de responsabilidades em funções.
- Testes de cenários-limite.

---

**Projeto de estudo e demonstração técnica — Estágio em Desenvolvimento de Software e Inteligência Artificial.**
