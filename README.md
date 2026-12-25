<div align="center">

  <p>─────────────────────── ✦ ───────────────────────</p>

  <h1>꒰ა Pipeline de Limpeza de Dados em Python ໒꒱</h1>

  <p>
    <i>Pipeline automatizado em Python com Pandas para gerar, auditar, limpar, classificar e exportar registros de vendas.</i>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-FFB7C5?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Pandas-E6E6FA?style=for-the-badge&logo=pandas&logoColor=555555" alt="Pandas" />
    <img src="https://img.shields.io/badge/Engenharia%20de%20Dados-FFD1DC?style=for-the-badge&logo=databricks&logoColor=white" alt="Engenharia de Dados" />
    <img src="https://img.shields.io/badge/ETL-Pipeline-E6E6FA?style=for-the-badge&logo=pandas&logoColor=555555" alt="ETL" />
  </p>

</div>

<br/>

### ✦ Resumo

Este projeto gera um conjunto de dados de vendas, identifica problemas de qualidade e cria um CSV contendo somente os registros considerados válidos.

O pipeline:

- gera dados brutos em `vendas.csv`;
- lê e valida as colunas obrigatórias;
- converte tipos numéricos e datas;
- remove registros duplicados;
- remove duplicidades pelo campo `id_venda`;
- classifica os registros como `VALIDO`, `PENDENTE` ou `SUSPEITO`;
- calcula o valor total de cada venda válida;
- exporta o resultado para `vendas_validas.csv`.

### ✦ Tecnologias

- **Python 3.x:** execução dos scripts e organização das etapas do pipeline.
- **Pandas:** leitura e escrita de CSV, limpeza de dados, validação e agregações.
- **CSV:** formato usado nos dados de entrada e saída.

### ✦ Estrutura do Projeto

```text
python-data-cleaning-pipeline/
├── gerar_dados.py
├── analisevendas.py
├── analise.py
├── vendas.csv
├── vendas_validas.csv
└── README.md
```

### ✦ Arquivos Python

- `gerar_dados.py`: cria o arquivo `vendas.csv` com 85 vendas válidas e registros com duplicatas e valores inválidos.
- `analisevendas.py`: executa toda a limpeza e exporta os registros válidos.
- `analise.py`: exemplo simples de execução da pipeline.

### ✦ Regras de Validação

São consideradas obrigatórias as colunas:

- `id_venda`
- `produto`
- `quantidade`
- `preco_unitario`
- `data`

Os registros são classificados da seguinte forma:

- **VALIDO:** possui produto, quantidade maior que zero, preço unitário maior que zero, identificador válido e data válida.
- **PENDENTE:** possui produto vazio ou nulo.
- **SUSPEITO:** possui identificador inválido, quantidade ou preço unitário menor ou igual a zero, ou data inválida.

As duplicatas completas são removidas antes da classificação. Também é mantido apenas o primeiro registro encontrado para cada `id_venda`.

### ✦ Como Executar

1. Instale o Python 3 e o Pandas:

```bash
pip install pandas
```

2. Clone o repositório:

```bash
git clone https://github.com/Madoard/python-data-cleaning-pipeline.git
cd python-data-cleaning-pipeline
```

3. Gere os dados brutos:

```bash
python gerar_dados.py
```

4. Execute a limpeza:

```bash
python analisevendas.py
```

Também é possível executar o exemplo de entrada alternativa:

```bash
python analise.py
```

Os scripts utilizam o diretório onde estão localizados como base, portanto funcionam mesmo quando executados a partir de outra pasta.

### ✦ Exemplo de Resultado

Os dados foram gerados com 100 linhas brutas e apresentaram, em uma execução recente:

```text
Registros lidos: 100
Duplicatas/remissões encontradas: 5
Registros após limpeza: 95

Distribuição dos status:
VALIDO      85
SUSPEITO     6
PENDENTE     4

Total de vendas válidas: 85
Faturamento válido: R$ 50440.00
```

O arquivo `vendas_validas.csv` contém somente registros com status `VALIDO`, incluindo a coluna `valor_total`.

### ✦ Resultado Esperado

- **100 registros brutos**
- **5 duplicatas exatas removidas**
- **95 registros únicos após a remoção das duplicatas**
- **85 registros válidos**
- **4 registros pendentes por produto ausente**
- **6 registros suspeitos por quantidade, preço ou data inválidos**

<br/>

<div align="center">
  <p>°•. ✦ .•° ────── ꒰ ✦ ꒱ ────── °•. ✦ .•°</p>
  <p><i>Feito por <b>Eduarda Gonçalves</b></i></p>
</div>
