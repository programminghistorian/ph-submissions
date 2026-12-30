---
title: "Streamlit para análise exploratória de dados"
slug: streamlit-para-analise-exploratoria-de-dados
layout: lesson
collection: lessons
date: YYYY-MM-DD
authors:
- Ruan Arthur Lima Santos
reviewers:
- Karla Oliveira
- Eric Brasil
editors:
- Aracele Torres
review-ticket: https://github.com/programminghistorian/ph-submissions/issues/690
difficulty: 
activity: 
topics: 
abstract: Short abstract of this lesson
avatar_alt: Visual description of lesson image
doi: XX.XXXXX/phen0000
---

{% include toc.html %}

## Objetivos da lição

Esta lição articula discussões sobre manipulação e visualização de dados com Python, temas já abordados no *Programming Historian* [^1]. Mais especificamente, apresentaremos o processo geral de construção de aplicações web interativas com o *framework* [Streamlit](https://streamlit.io/) (em inglês).

Para acompanhar esta lição, pressupõe-se conhecimento intermédio ou avançado de Python, incluindo:

- Conhecimento dos principais métodos dos *Built-in Types* (em português, tipos embutidos/nativos) da linguagem, sobretudo, de dicionários e listas;
- Gerenciamento de contexto com `with`, como em `with open()`;
- Experiência com estruturas de repetição (em inglês, *loops*), tanto `while` quanto `for`;
- Construção de funções, incluindo argumentos, tipagem, tratamento de erros e uso de `return` condicional;
- Manipulação básica de arquivos, utilizando recursos como `with open()`, `pathlib` e `json`;
- Familiaridade básica com `requests.get()` e as suas respectivas *exceptions* (em português, exceções);
- Conhecimento intermédio ou avançado de Pandas;
- Noções de desenvolvimento de *software*, especialmente, no que diz respeito à separação e à integração entre *front-end* (interface do usuário) e *back-end* (lógica por trás da interface).

Além dos conhecimentos de Python, é desejável familiaridade com algum terminal (por exemplo, PowerShell, Git Bash, entre outros), uma vez que comandos, como `cd`, serão úteis para reproduzir os procedimentos apresentados nesta lição.

No final, seremos capazes de integrar a manipulação, visualização e apresentação de dados num único fluxo de trabalho, reprodutível e voltado para a construção de aplicações interativas para pesquisas em Humanidades Digitais. Mais especificamente, veremos como diferentes etapas da pesquisa nesta área podem ser articuladas em aplicações web desenvolvidas com Streamlit.

Para isso, pretende-se oferecer uma visão geral e orientada sobre conceitos, possibilidades e procedimentos relevantes para o desenvolvimento de aplicações com o *framework*, tomando como referência um caso prático. O código da aplicação está escrito em inglês, seguindo as convenções da programação, mas os demais exemplos e comentários serão apresentados em português.

## Introdução

É comum que as visualizações de dados sejam desenvolvidas por meio de ferramentas prontas, como interfaces pré-configuradas ou plataformas *low-code*. Embora estas alternativas sejam úteis em diversos contextos, utilizar uma linguagem de programação para construir visualizações oferece vantagens importantes para a pesquisa científica. Entre elas, destacam-se o maior controle e conhecimento sobre as diferentes etapas da pesquisa — da coleta ou produção dos dados à sua visualização —, a possibilidade de personalizar a interface conforme as demandas e os objetivos do estudo, além de maior transparência e segurança na maneira como os dados são manipulados, armazenados e apresentados.

É neste contexto que os *frameworks* [^2] se tornam relevantes. Por exemplo, o Streamlit é um *framework* de código aberto (*open-source*) que transforma *scripts* Python em aplicações web interativas (Streamlit, 2026). Com ele, não precisamos de configurar uma API (*Application Programming Interface*; em português Interface de Programação de Aplicações), desenvolver códigos em JavaScript ou lidar com outros aspectos mais específicos do desenvolvimento web. Isto permite-nos concentrar esforços na lógica do *software*, no processamento dos dados e na implementação de *widgets* (em português, componentes interativos).

Para compreender o funcionamento do Streamlit e explorar parte das suas possibilidades, esta lição acompanha o desenvolvimento de um exemplo de visualização baseado nas despesas de deputados federais brasileiros. Ao longo do processo, serão apresentadas e discutidas as motivações para as principais decisões tomadas durante a construção da aplicação (em inglês, *app*).

## Como reproduzir a lição

A aplicação foi desenvolvida utilizando a versão [Python 3.14.4](https://www.python.org/downloads/release/python-3144/), tendo como versão mínima testada a [Python 3.11.9](https://www.python.org/downloads/release/python-3119/). Em ambos os casos, foi utilizada a versão 1.56.0 do Streamlit.

Para verificar a compatibilidade dos procedimentos apresentados com a versão do Python instalada no seu ambiente local, avance até à sexta etapa e execute o seguinte comando:

```bash
py -VERSÃO -m pip install --dry-run -r requirements.txt # Windows

pythonVERSÃO -m pip install --dry-run -r requirements.txt # Linux/macOS
```

Lembre-se de substituir 'VERSÃO' por uma versão válida do Python — como `py -3.11` (Windows) e `python3.11` (Linux/macOS) — e de adaptar o comando ao terminal utilizado.

1) Baixe o arquivo [`licao.zip`](https://github.com/programminghistorian/ph-submissions/raw/gh-pages/assets/streamlit-para-analise-exploratoria-de-dados/licao.zip).

2) Extraia o seu conteúdo para o diretório da sua preferência, como '~/Documents/licao/'.

Na pasta extraída, deverá constar a seguinte estrutura:

```bash
licao/
└───app.py
└───config.py
└───examples.py
└───utils.py
└───requirements.txt
└───etl/
    └───extract.py
    └───transform.py
    └───load.py
└───components/
    └───main.py
    └───sidebar/
        └───extract_section.py
        └───transform_section.py
        └───data_buttons.py
└───data/
    └───raw/
    └───output/
    └───example/
        └───example.csv
        └───example_deputies.json
        └───example_deputies_expenses.json
```

Feito isto, precisamos de preparar o ambiente de desenvolvimento e executar a aplicação localmente. Embora o processo seja semelhante nos diferentes sistemas operacionais, é importante observar as particularidades do terminal utilizado (PowerShell, Git Bash, terminal nativo do Linux, etc.).

Em geral, as principais dificuldades estão relacionadas com as diferenças na representação dos caminhos de arquivos e diretórios entre sistemas operacionais e terminais. Para contornar este problema, recomendo utilizar a tecla *Tab* para autocompletar nomes de diretórios e arquivos, reduzindo erros de digitação e facilitando a identificação dos caminhos corretos.

3) Abra o terminal de sua preferência.

4) Navegue até ao diretório no qual os arquivos da lição se encontram (como 'C:\Users\Seu_Usuario\Documents\licao\') com o comando `cd`:

```bash
cd ~/Documents/licao
```

5) Crie um ambiente virtual:

```bash
python -m venv .venv # Windows

python3 -m venv .venv # Linux/macOS
```

6) Ative o ambiente:

```bash
.\.venv\Scripts\Activate.ps1 # Windows (PowerShell)

source .venv/bin/activate # Linux/macOS
```

Verifique se o indicador `(.venv)` aparece no início ou no final da linha do terminal, como no exemplo `(.venv) PS C:\Users\SeuUsuario\Documents\licao>` (PowerShell). Caso contrário, repita a quinta etapa ou verifique se alguma etapa anterior foi ignorada.

7) Instale as dependências do projeto:

> Nota: caso queira atualizar o gerenciador de pacotes que utilizaremos ([`pip`](https://pypi.org/project/pip/)), execute `python.exe -m pip install --upgrade pip` antes.

```bash
pip install -r .\requirements.txt # Windows (PowerShell)

pip install -r requirements.txt # Linux/macOS
```

8) Execute a aplicação:

```bash
streamlit run .\app.py # Windows (PowerShell)

streamlit run app.py # Linux/macOS
```

Assim, o Streamlit iniciará um servidor local — geralmente disponível na porta [8501](http://localhost:8501) —, e a aplicação estará pronta para ser utilizada no navegador. Para interrompê-la, regresse ao terminal em que foi executado o comando da oitava etapa e pressione *Ctrl+C*.

Nas próximas etapas, exploraremos como cada parte da aplicação está organizada, como funciona e como se relaciona com as demais.

## Como desenvolver um programa de análise de dados?

De maneira geral, uma aplicação de análise de dados, seja exploratória ou não, procura conferir inteligibilidade aos processos de extração, transformação e carregamento (em inglês, *extract, transform and load* ou ETL). O problema é que ETL não expressa, por si só, a complexidade e os desafios envolvidos em cada etapa.

Muitas vezes, a extração (em inglês, *extract*) depende da disponibilidade de dados secundários e nem sempre conta com APIs para a sua obtenção. Nesses casos, os pesquisadores precisam de recorrer a outras técnicas de coleta, como o [download de páginas web](https://programminghistorian.org/pt/licoes/download-paginas-web-python) ou a raspagem de dados (em inglês, *web scraping*). Mas, estas alternativas estão longe de ser triviais, pois exigem conhecimentos sobre a estrutura dos documentos, os protocolos de comunicação e, em alguns casos, sobre a a própria arquitetura das plataformas de onde os dados são obtidos.

De maneira semelhante, a etapa de transformação (em inglês, *transform*) apresenta inúmeros desafios relacionados com a heterogeneidade, inconsistência e qualidade dos dados extraídos. É comum encontrar registos duplicados, valores ausentes, erros de codificação, formatos incompatíveis e informações organizadas segundo estruturas distintas. Estas situações exigem procedimentos de limpeza, padronização e adequação dos dados aos objetivos da pesquisa.

E, por fim, a etapa de carregamento (em inglês, *load*) — responsável tanto pelo armazenamento dos dados após as etapas anteriores quanto pela sua leitura e disponibilização aos demais *scripts* que compõem o projeto — também exige atenção. É necessário considerar os diferentes formatos e estruturas de dados utilizados, além de aspetos como organização, otimização do acesso, integridade e segurança das informações, tendo em vista a sua utilização e preservação a longo prazo.

Mas se, por um lado, o nosso acrónimo encobre as dificuldades do percurso que evoca, por outro lado, reflete uma questão geral bastante relevante: o problema da [modularização](https://programminghistorian.org/pt/licoes/reutilizacao-codigo-modularidade-python). Como observaram Turkel e Crymble (2012), 'Programas de computador podem-se tornar longos, pesados e confusos sem mecanismos especiais para gerenciar a complexidade'. Esta constatação leva-nos a separar os nossos *scripts* por razões conceituais — como decisões relacionadas com o design da arquitetura [^3] — e/ou práticas, além de promover a reutilização de variáveis, funções e blocos de código mais abrangentes. Por esta razão, interessa-nos que a distinção entre as etapas do ETL se reflita, pelo menos, na organização dos *scripts*.

Assim, um aspecto fundamental para desenvolvermos uma aplicação como esta — e, na verdade, qualquer outra — é refletir sobre os nossos objetivos, as configurações (em inglês, *features*) desejadas e até onde pretendemos avançar na estruturação do projeto. Isto significa, antes de começar, avaliar criticamente até que ponto podemos, conseguimos e precisamos de investir na elaboração de um código desacoplado, organizado em camadas, estruturado em serviços, entidades, etc.

Em termos mais práticos, o que buscamos é um equilíbrio entre o [*future-proofing*](https://en.wikipedia.org/wiki/Future-proof) (em português, à prova ou preparar para o futuro) e a [*over-engineering*](https://en.wikipedia.org/wiki/Overengineering) (em português, engenharia excessiva). Naturalmente, esta decisão depende, em alguma medida, das nossas disposições sociais e das condições em que organizamos o nosso fluxo de trabalho. Neste sentido, deixo uma sugestão ao leitor: em vez de se angustiar tentando encontrar o caminho ideal para desenvolver um *software* — 'começo pelo *front-end* ou pelo *back-end*?', por exemplo [^5] —, simplesmente comece pelo que lhe parecer mais produtivo, simples ou familiar. Este foi o verdadeiro [*leitmotiv*](https://pt.wikipedia.org/wiki/Leitmotiv) (em português, motivo condutor) que orientou a construção da aplicação apresentada nesta lição.

Portanto, considerando este conjunto de questões, foram tomadas as seguintes decisões ao longo do processo:

- A lição utiliza os [Dados Abertos da Câmara dos Deputados](https://dadosabertos.camara.leg.br/swagger/api.html), que disponibilizam uma API pública e [documentada](https://dadosabertos.camara.leg.br/howtouse/2023-12-26-dados-ceap.html).

- Não foram realizados procedimentos extensivos de limpeza ou validação dos dados antes de seu armazenamento ou carregamento, considerando os objetivos específicos desta lição (demonstrar as potencialidades do *framework* para análises exploratórias).

- Os dados brutos e processados não foram armazenados num banco de dados — abordagem mais adequada para aplicações com requisitos mais robustos de processamento e segurança —, mas em arquivos .json e .csv, respectivamente.

Considerando as questões apresentadas, a aplicação está organizada da seguinte maneira:

- **app.py**: responsável por organizar os componentes (em inglês, *components*) do projeto, além de gerenciar explicitamente algumas variáveis de sessão.

- **config.py**: *script* que centraliza as constantes utilizadas no projeto.

- **examples.py**: responsável por coletar, preparar e armazenar os dados no diretório 'data/example'.

- **utils.py**: reúne duas funções de caráter mais abrangente, que não se restringem necessariamente a um conceito ou subdiretório específico.

- **requirements.txt**: lista as dependências utilizadas no desenvolvimento da aplicação.

- **etl/**: subdiretório dedicado ao *back-end*, isto é, às funções de extração, transformação e armazenamento/carregamento dos dados utilizados pela aplicação. É composto pelos *scripts* **extract.py**, **transform.py** e **load.py**.

- **components/**: subdiretório que reúne os *scripts* do *front-end*, organizados entre a secção principal da aplicação (**main.py**) e os componentes que constituem a sua barra lateral (em inglês, *sidebar*) (**extract_section.py**, **transform_section.py** e **data_buttons.py**).

- `+**data/**: subdiretório destinado exclusivamente ao armazenamento dos dados utilizados pela aplicação, tanto os dados brutos (**raw/**) quanto os dados processados, representados pelos arquivos **output/output.csv** e **example/example.csv** [^4].

Observe que seguimos o que discutimos anteriormente: a organização dos diretórios e arquivos não é meramente uma questão de conveniência ou preferência pessoal, mas uma maneira de materializar, na estrutura do projeto, as distinções conceituais e funcionais que orientam o seu desenvolvimento. A separação entre **etl/** e **components/**, por exemplo, procura estabelecer uma diferenciação entre as operações responsáveis pelo processamento dos dados e aquelas relacionadas com a sua apresentação e com a interação com o usuário. Da mesma forma, a centralização das configurações em **config.py**, o agrupamento de funções de uso mais abrangente em **utils.py** e a separação dos arquivos de dados em **data/** buscam reduzir a dispersão de responsabilidades e facilitar a localização, manutenção e reutilização dos diferentes elementos do programa.

Evidentemente, esta organização não deve ser compreendida como um modelo universal ou como uma arquitetura rígida. Trata-se de uma solução construída em função dos objetivos, das dimensões e das necessidades específicas da aplicação apresentada. À medida que o programa cresce, que novas funcionalidades são incorporadas ou que determinadas operações se tornam mais complexas, pode ser necessário revisar a estrutura, subdividir módulos ou mesmo introduzir novas camadas de abstração.

Portanto, o importante é que a organização acompanhe a complexidade efetiva do projeto, em vez de antecipar problemas hipotéticos por meio de abstrações desnecessárias. Afinal, modularizar não significa multiplicar arquivos e diretórios, mas estabelecer divisões coerentes que tornem o código mais inteligível, manejável e passível de manutenção.

## Sobre o ETL

### *Extract*

Como o nosso objetivo é construir uma aplicação para análise exploratória de dados sobre deputados brasileiros, podemos identificar duas categorias principais de interesse: informações gerais sobre o conjunto de deputados e informações específicas sobre determinados indivíduos. Essa distinção traduz-se em duas funções distintas em **extract.py**: `get_deputies()` e `get_deputies_expenses()`, responsáveis, respectivamente, pela coleta de informações gerais sobre os deputados e de dados relativos às suas despesas.

```python
# Imports
import time
import requests
from typing import Any
from random import randint

# Functions
def format_api(raw_api: str) -> str:
    return raw_api.rstrip("/")

def get_deputies(
    api: str,
    ids_legis: list[str | int] | None = None
) -> list[dict[str, Any]] | str:
    """
    *Retrieves deputies from one or more legislative terms, if specified.
    Otherwise, retrieves only those currently in office at the time the
    request is made.*

    ---

    :red[*Returns an error message if an HTTP error, invalid URL, connection failure, timeout, or invalid JSON response occurs.*]
    
    :blue[***See details at: `etl/extract.py`.***]
    """

    api = format_api(raw_api=api)

    params: dict[str, Any] = {"itens": 100}
    
    if ids_legis is not None:
        params["idLegislatura"] = ids_legis
    
    pages = 0
    deputies = []
    url = f"{api}/deputados"
        
    while True:

        pages += 1

        params["pagina"] = pages
        
        try:

            res = requests.get(
                url,
                timeout=15,
                params=params,
                headers={"accept": "application/json"},                
            )

            res.raise_for_status()

        except requests.exceptions.HTTPError as error:
            return f"HTTP error while fetching the URL ({url}) — {error}"
        
        except requests.exceptions.InvalidURL as error:
            return f"The provided URL ({url}) is invalid — {error}"

        except requests.exceptions.ConnectionError as error:
            return f"Unable to establish a connection to the API ({url}) — {error}"

        except requests.exceptions.Timeout as error:
            return f"Request timed out ({url}) — {error}"

        except Exception as error:
            return f"""Unexpected error during data extraction — {error}"""

        try:
            data = res.json()

        except requests.exceptions.InvalidJSONError as error:
            return f"Invalid JSON — {error}"

        if "dados" not in data:
            return 'JSON response is missing the "dados" key.'

        if not isinstance(data.get("dados"), list):
            return 'JSON missing a valid list in the "dados" key!'
        
        if not data["dados"]:
            return 'The JSON response contains no data.'
        
        deputies.extend(data["dados"])

        if not any(link["rel"] == "next" for link in data["links"]):
            break

        time.sleep(randint(1,3))

    return deputies

def get_deputies_expenses(
    api: str,
    ids: list[str | int],
    years: list[str | int] | None = None,
    ids_legis: list[str | int] | None = None
) -> dict[str, list[dict[str, Any]]] | str:
    """
    *Retrieves deputies' expenses for the specified years or legislative terms.*

    ---

    :red[*Returns an error message if an HTTP error, invalid URL, connection failure, timeout, or invalid JSON response occurs. If a deputy has no recorded expenses, an empty list is returned for that deputy, and the data collection process continues normally.*]
    
    :blue[***See details at: `etl/extract.py`.***]
    """

    if not ids:
        return "Empty IDs!"

    if years is None and ids_legis is None:
        return "You must provide a year or a legislative term!"

    api = format_api(raw_api=api)
    
    ids = list(dict.fromkeys(map(str, ids)))

    params: dict[str, Any] = {"itens": 100}

    if years is not None:
        params["ano"] = years
    
    if ids_legis is not None:
        params["idLegislatura"] = ids_legis

    data = {}
    
    for id in ids:

        url = f"{api}/deputados/{id}/despesas"

        pages = 0
        total_expenses = []
        
        while True:

            pages += 1
            params["pagina"] = pages

            try:

                res = requests.get(
                    url,
                    timeout=15,
                    params=params,
                    headers={"accept": "application/json"},                
                )

                res.raise_for_status()

            except requests.exceptions.HTTPError as error:
                return f"HTTP error while fetching the URL ({url}) — {error}"
            
            except requests.exceptions.InvalidURL as error:
                return f"The provided URL ({url}) is invalid — {error}"

            except requests.exceptions.ConnectionError as error:
                return f"Unable to establish a connection to the API ({url}) — {error}"

            except requests.exceptions.Timeout as error:
                return f"Request timed out ({url}) — {error}"

            except Exception as error:
                return f"""Unexpected error during data extraction — {error}"""

            try:
                data_json = res.json()

            except requests.exceptions.InvalidJSONError as error:
                return f"Invalid JSON — {error}"

            if "dados" not in data_json:
                return 'JSON response is missing the "dados" key.'

            if not isinstance(data_json.get("dados"), list):
                return 'JSON missing a valid list in the "dados" key!'
            
            total_expenses.extend(data_json["dados"])

            if not any(link["rel"] == "next" for link in data_json["links"]):
                break

            time.sleep(randint(1, 3))

        data.update({
            str(id): total_expenses
        })

        time.sleep(randint(1,2))

    return data
```

O código implementa duas funções para a extração de dados da API da Câmara dos Deputados, utilizando requisições HTTP (*Hypertext Transfer Protocol*; em português, Protocolo de Transferência de Hipertexto) por meio da biblioteca `requests`. Ambas permitem recuperar informações de maneira paginada, combinando estruturas de repetição (`while`) com o incremento do número de páginas (`pages`). Além disso, tratam possíveis erros durante a comunicação com a API e reúnem os resultados em estruturas de dados do Python: uma lista (`list[dict[str, Any]]`) e um dicionário (`dict[str, list[dict[str, Any]]]`), respectivamente.

Inicialmente, utilizámos `format_api()` para normalizar a URL fornecida, removendo eventuais barras (`/`) no final do endereço e evitando problemas na construção das URLs utilizadas nas requisições. Em seguida, temos `get_deputies()`, que recebe como parâmetros o endereço da API e, opcionalmente, uma lista de legislaturas. Quando fornecida, esta lista permite filtrar a consulta pelas legislaturas especificadas. Caso contrário, a função retorna os deputados que estão em exercício no momento da requisição.

Com os parâmetros da requisição estabelecidos, são realizadas consultas sucessivas ao *endpoint* (em português, ponto de acesso) `/deputados`, incrementando-se o número da página a cada solicitação. As respostas são, então, convertidas de JSON para estruturas de dados do Python — desde que, é claro, nenhum erro ocorra. Para isso, a função verifica se a resposta contém a chave `dados`, se o seu conteúdo corresponde a uma lista válida e se existem registos disponíveis antes de dar continuidade ao processo.

Em seguida, verificamos se existe um *link* (em português, ligação) para a próxima página (`next`), a fim de determinar se a extração deve continuar. Enquanto houver páginas adicionais, a execução aguarda um intervalo aleatório de um a três segundos (`time.sleep(randint(1, 3))`) antes de realizar a próxima requisição, reduzindo a frequência de acesso à API. Caso ocorra algum problema durante a comunicação — como erros HTTP, URLs inválidas, falhas de conexão, tempo limite excedido ou respostas JSON inválidas —, a função interrompe a execução e retorna uma mensagem descrevendo o erro identificado. No final, caso o processo seja concluído sem problemas, obtemos uma lista contendo os dados de todos os deputados consultados:

```json
// Deputados em data/example/example_deputies.json
[
    {
        "id": 204554,
        "uri": "https://dadosabertos.camara.leg.br/api/v2/deputados/204554",
        "nome": "Abílio Santana",
        "siglaPartido": "PHS",
        "uriPartido": "https://dadosabertos.camara.leg.br/api/v2/partidos/36833",
        "siglaUf": "BA",
        "idLegislatura": 56,
        "urlFoto": "https://www.camara.leg.br/internet/deputado/bandep/204554.jpg",
        "email": null
    },
    // ...
    {
        "id": 160592,
        "uri": "https://dadosabertos.camara.leg.br/api/v2/deputados/160592",
        "nome": "Zeca Dirceu",
        "siglaPartido": "PT",
        "uriPartido": "https://dadosabertos.camara.leg.br/api/v2/partidos/36844",
        "siglaUf": "PR",
        "idLegislatura": 56,
        "urlFoto": "https://www.camara.leg.br/internet/deputado/bandep/160592.jpg",
        "email": null
    }
]
```

A função `get_deputies_expenses()` segue o mesmo raciocínio geral, mas depende de dois conjuntos de parâmetros: 1) uma lista específica de deputados; e 2) pelo menos um critério de filtragem temporal, representado por uma lista de anos ou legislaturas. Ou seja, a função exige que a lista de deputados não esteja vazia e que pelo menos um dos parâmetros de filtragem temporal — ano ou legislatura — seja informado.

Antes de iniciar as consultas, os identificadores dos deputados são convertidos em *strings* (em português, cadeias de caracteres) e eventuais duplicados são removidos, preservando-se a ordem original dos elementos. Em seguida, os identificadores (`ids`) são percorridos individualmente, construindo-se uma URL específica para cada deputado por meio do *endpoint* `/deputados/{id}/despesas`. As requisições seguem os mesmos parâmetros de paginação utilizados na função anterior, com um limite de 100 registos por página e, quando informados, a aplicação dos filtros de ano e legislatura.

Por fim, as despesas de cada deputado são armazenadas num dicionário, utilizando o identificador do parlamentar como chave e a respectiva lista de despesas como valor. Desta maneira, a função retorna um dicionário que reúne as despesas de todos os deputados consultados, organizadas individualmente por identificador:

```json
// Deputados e suas despesas em data/example/example_deputies_expenses.json

{
    "204554": [],
    "204521": [],
    "204379": [
        {
            "ano": 2023,
            "mes": 2,
            "tipoDespesa": "DIVULGAÇÃO DA ATIVIDADE PARLAMENTAR.",
            "codDocumento": "7504655",
            "tipoDocumento": "Nota Fiscal",
            "codTipoDocumento": 0,
            "dataDocumento": "2023-03-02T00:00:00",
            "numDocumento": "3",
            "valorDocumento": 5000.0,
            "urlDocumento": "https://www.camara.leg.br/cota-parlamentar/documentos/publ/3308/2023/7504655.pdf",
            "nomeFornecedor": "FABULO RAMOM NUNES",
            "cnpjCpfFornecedor": "48462310000154",
            "valorLiquido": -5000.0,
            "valorGlosa": 0.0,
            "numRessarcimento": "",
            "codLote": 1912021,
            "parcela": 0
        },
        // ...
    ],
    /// ...
}
```

### *Transform*

```python
# Imports
import math
import pandas as pd
from pathlib import Path
from etl.load import read_json
from config import EXPENSES_COLUMNS

# Functions
def format_brl(value: int | float) -> str:
    if not math.isfinite(value):
        return "N/A"

    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def create_df(
    raw_deputies_file: Path,
    raw_expenses_file: Path
) -> pd.DataFrame:

    df_deputies = pd.read_json(raw_deputies_file)
    expenses = read_json(raw_expenses_file)

    df_expenses = pd.DataFrame(
        [
            {"id": int(id), **expense}
            for id, expenses_list in expenses.items()
            for expense in expenses_list
        ]
    )
    
    df = df_deputies.merge(df_expenses, on="id", how="left")

    return df

def table_of_counts_and_percentages(
    data: pd.DataFrame,
    column_to_count: str,
    axis_new_name: str | None = None
) -> pd.DataFrame:

    counts = (
        data[column_to_count]
        .value_counts()
        .rename_axis(axis_new_name)
        .reset_index(name="Count")
    )

    counts["Percentage"] = (
        counts["Count"] / counts["Count"].sum() * 100
    ).round(2)

    counts["Count"] = counts["Count"].apply(
        lambda x: f"{x:,}".replace(",", ".")
    )

    counts["Percentage"] = counts["Percentage"].apply(
        lambda x: f"{x:.2f}%"
    )

    return counts

def filter_by_subject(
    data: pd.DataFrame,
    subject_name: str,
    subject_column: str = "nome"
) -> pd.DataFrame | str:

    if subject_column not in data.columns:
        return f"Column '{subject_column}' not found in DataFrame."

    return data.loc[data[subject_column] == subject_name].copy()

def monthly_expenses(
    data: pd.DataFrame,
    expense_column: str
) -> pd.DataFrame:

    df = data.copy()

    df[expense_column] = pd.to_numeric(
        df[expense_column],
        errors="coerce"
    )

    df["Positive"] = df[expense_column].clip(lower=0)
    df["Negative"] = df[expense_column].clip(upper=0)
    df["Absolute"] = df[expense_column].abs()

    monthly = (
        df.groupby(["ano", "mes"])[
            [expense_column, "Positive", "Negative", "Absolute"]
        ]
        .sum()
        .reset_index()
        .sort_values(["ano", "mes"])
    )

    monthly = monthly.rename(
        columns={
            expense_column: "Balance",
            "Absolute": "Absolute Total"
        }
    )

    monthly["Period"] = pd.to_datetime(
        dict(
            year=monthly["ano"].astype(int),
            month=monthly["mes"].astype(int),
            day=1
        )
    )

    return monthly

def calculate_total_expenses(
    data: pd.DataFrame,
    expense_columns: list[str] = EXPENSES_COLUMNS,
    format_to_brl: bool = True
) -> dict[str, dict[str, float | int | str]]:

    results = {}

    for column in expense_columns:
        values = pd.to_numeric(data[column], errors="coerce")

        positive = values[values > 0].sum()
        negative = values[values < 0].sum()
        balance = values.sum()
        absolute = values.abs().sum()

        metrics = {
            "Positive": positive,
            "Negative": negative,
            "Balance": balance,
            "Absolute Total": absolute
        }

        if format_to_brl:
            metrics = {
                key: format_brl(value)
                for key, value in metrics.items()
            }

        results[column] = metrics

    return results
```

Neste caso, diferentemente de um fluxo de ETL mais próximo dos contextos profissionais, apenas uma das funções (`create_df()`) é efetivamente aplicada no processamento dos dados após a sua extração. As demais realizam operações de manipulação voltadas para a apresentação posterior dessas informações. Ainda assim, considerando que se trata de procedimentos de tratamento de dados relativamente independentes do *framework*, optou-se por mantê-las neste módulo, preservando a separação entre a lógica de manipulação dos dados e os componentes responsáveis pela sua apresentação.

Aqui temos duas funções mais simples: `format_brl()`, que formata valores numéricos segundo o padrão monetário brasileiro, utilizando duas casas decimais e os separadores adequados para milhares e decimais; e `filter_by_subject()`, uma função genérica para filtrar um *DataFrame* com base num valor específico de determinada coluna, retornando apenas os registos correspondentes ao nome informado.

Por sua vez, a função `create_df()` realiza a integração dos dados cadastrais dos deputados (obtidos por meio de `get_deputies()`) com os seus respectivos registos de despesas. Para isso, carrega os arquivos JSON, transforma os registos de despesas num *DataFrame* do Pandas, incorpora o identificador de cada deputado a cada registo e realiza uma junção entre as duas bases a partir da coluna **id**.

`table_of_counts_and_percentages()` produz uma tabela de frequências absolutas e relativas para uma coluna específica de um *DataFrame*. Para isso, contabiliza as ocorrências de cada valor distinto e, em seguida, calcula a sua proporção percentual em relação ao total de registos. Por fim, formata as frequências com separadores de milhar e os percentuais com duas casas decimais.

`monthly_expenses()` organiza os registos de despesas por ano e mês, calculando diferentes métricas para cada período. Inicialmente, converte os valores da coluna de despesas para o formato numérico e separa os valores positivos e negativos, além de calcular os seus respectivos valores absolutos. Em seguida, agrupa os registos por ano e mês, soma cada uma dessas categorias e ordena os resultados cronologicamente. Por último, renomeia as colunas das métricas e cria uma coluna **Period**, convertendo ano e mês em datas para facilitar análises e visualizações de séries temporais, como as disponibilizadas pelo Streamlit.

Por fim, temos `calculate_total_expenses()`, função que calcula indicadores agregados para uma ou mais colunas de despesas, utilizando, por padrão, aquelas definidas em **EXPENSES_COLUMNS**. Para cada coluna, calcula a soma dos valores positivos, a soma dos valores negativos, o saldo resultante e o total absoluto das movimentações, desconsiderando valores que não possam ser convertidos em números. Opcionalmente, os resultados são formatados segundo o padrão monetário brasileiro por meio de `format_brl()`. No final, a função retorna um dicionário contendo as métricas calculadas para cada categoria de despesa.

A definição dos procedimentos de tratamento e agregação dos dados financeiros foi orientada pela leitura da documentação da API de Dados Abertos da Câmara dos Deputados, especialmente, no que se refere aos campos relativos à Cota para o Exercício da Atividade Parlamentar (CEAP). Essa etapa evidenciou a necessidade de considerar não apenas os valores monetários registados, mas também os critérios aplicados na sua composição e interpretação.

Neste sentido, destacou-se a distinção entre **valorDocumento**, correspondente ao valor de face do documento fiscal; **valorGlosa**, referente aos valores não reconhecidos ou não cobertos pela cota parlamentar; e **valorLiquido**, que representa o valor resultante da subtração entre os dois campos anteriores e, portanto, o montante efetivamente debitado da cota.

Também importa esclarecer outras questões, antes de seguirmos: durante a exploração inicial dos dados, identificou-se a ocorrência de registos com valores negativos, particularmente, na variável **valorLiquido**. A partir da análise e leitura da API, a conclusão emergente é que tais ocorrências não deveriam ser interpretadas como erros de registo ou eliminadas durante o tratamento dos dados, pois valores negativos podem estar associados a situações específicas, como compensações decorrentes da não utilização de passagens aéreas.

A discrepância observada entre a soma algébrica dos valores de **valorLiquido** e o total de despesas apresentado na interface oficial da Câmara dos Deputados reforçou a importância dessa abordagem — veja, por exemplo, o caso de Glauber Braga (PSOL) na [Câmara](https://www.camara.leg.br/cota-parlamentar/resultado-pesquisa-1?tipoPesquisa=deputado&dataInicial=01%2F2023&dataFinal=12%2F2023&tipoDetalhe=T&tipoSolicitante=D&idSolicitante=2001&legislatura=56) e na aplicação.

Então, em vez de assumir que a agregação direta dos registos reproduziria necessariamente os indicadores apresentados pelo portal institucional, dei preferência a construir métricas complementares, tornando possível um melhor exame dos valores monetários sob diferentes perspectivas. Assim, para cada variável em **EXPENSES_COLUMNS**, passaram a ser calculadas quatro medidas: a soma dos valores positivos, a soma dos valores negativos, o saldo resultante da soma de todos os registos e a soma dos valores absolutos. Isto permite diferenciar, respectivamente, os lançamentos positivos/negativos, o resultado líquido das operações e a magnitude dos registos.

Assim, em consonância com os princípios de uma boa análise exploratória, esta abordagem parte do entendimento de que não devemos antecipar interpretações definitivas sobre os dados, mas construir instrumentos adequados à sua pesquisa — os quais também permanecem sujeitos a críticas e reelaborações. A preservação dos registos originais, associada à construção de métricas alternativas e à visualização interativa (que abordaremos adiante), favorece uma exploração mais transparente dos dados [^6]. Também por isso cabe ressaltar que as possibilidades de exploração e os instrumentos apresentados nesta lição refletem os limites de tempo e escopo do seu desenvolvimento, não esgotando, portanto, as possibilidades de análise nem dispensando revisões e aprimoramentos posteriores.

### *Load*

```python
# Imports
import json
import pandas as pd
from pathlib import Path
from config import DEFAULT_ENCODING

# Functions
def save_json(
    data: dict | list,
    file: Path,
    file_encoding: str = DEFAULT_ENCODING
) -> bool | str:

    if not isinstance(file, Path):
        return "The Python object is not an instance of Path."
    
    try:

        with open(file, 'w', encoding=file_encoding) as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        return True
    
    except (OSError, TypeError, ValueError) as error:
        return f"Error saving JSON file {file} — {error}"

def read_json(
    file: Path,
    file_encoding: str = DEFAULT_ENCODING
) -> dict | list | str:

    if not isinstance(file, Path):
        return "The Python object is not an instance of Path."
    
    try:

        with open(file, 'r', encoding=file_encoding) as f:
            res = json.load(f)

        return res
    
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as error:
        return f"Error reading JSON file {file} — {error}"

def save_csv(
    data: pd.DataFrame,
    file: Path,
    file_encoding: str = DEFAULT_ENCODING
) -> bool | str:

    try:
        data.to_csv(file, index=False, encoding=file_encoding)
        return True

    except (OSError, UnicodeEncodeError, ValueError) as error:
        return f"Error saving the CSV file {file} — {error}"
```

`save_json()` salva dados estruturados em formato JSON: recebe um dicionário ou uma lista, o caminho do arquivo e, opcionalmente, a codificação de caracteres utilizada. Antes de realizar a gravação, verifica se o caminho fornecido é uma instância de `Path`, utiliza a biblioteca `json` para serializar os dados, aplicando indentação de quatro espaços e preservando caracteres não [ASCII](https://en.wikipedia.org/wiki/ASCII) (*American Standard Code for Information Interchange*; em português, Código Padrão Americano para o Intercâmbio de Informação), e retorna `True` (em caso de sucesso) ou uma mensagem descritiva (caso ocorra algum erro durante a gravação).

Já `read_json()` realiza a operação inversa, carregando dados armazenados em arquivos JSON. Recebe o caminho do arquivo e a codificação desejada, verifica se o caminho corresponde a uma instância de `Path` e utiliza `json.load()` para interpretar o conteúdo do arquivo. Os dados são retornados como um dicionário ou uma lista, conforme a sua estrutura original, ou como *string* caso ocorram erros de leitura, problemas de codificação ou conteúdo JSON inválido.

Finalmente, `save_csv()` exporta um *DataFrame* do Pandas para um arquivo no formato .csv. Tem como parâmetros o conjunto de dados, o caminho de destino e a codificação de caracteres, utilizando o método `to_csv()` para realizar a gravação — que não inclui o índice do *DataFrame* como uma coluna adicional no arquivo —, retornando `True` quando a operação é concluída com sucesso, ou uma mensagem erro.

A principal vantagem de utilizar esstas funções é padronizar as operações de leitura e gravação de arquivos, centralizando tanto a execução dos procedimentos quanto o tratamento de possíveis erros. Dessa forma, evita-se a repetição de trechos de código em diferentes partes do projeto, tornando a sua implementação mais enxuta e consistente. Para além disso, a padronização dos retornos facilita a identificação de falhas e permite que outras funções utilizem esses métodos sem precisar de implementar individualmente mecanismos de validação e tratamento de exceções, o que contribui para a modularidade e manutenção do projeto.

## Noções gerais do Streamlit

Para mais informações sobre os componentes disponibilizados pelo Streamlit, consulte a [documentação oficial](https://docs.streamlit.io/) (em inglês). Além disso, os tutoriais oferecidos pela equipe do próprio *framework* ajudam a compreender a sintaxe e a dinâmica dos componentes básicos. Mas, de modo geral, há três formas principais de uso: `st.funcao(argumento)`, `with st.funcao(argumento)` e `if st.funcao(argumento)`. Por exemplo:

```python
import streamlit as st # Forma convencional de importar a biblioteca

# with st.funcao(argumento)
with st.expander("Visualizar deputados", expanded=True, width="stretch"): # <-- Painel expansível

            # st.funcao(argumento)
            st.write("Deputados...") # <-- Escreve um texto qualquer

# if st.funcao(argumento)
if st.button("Extrair deputados", width="stretch"): # <-- Botão

    st.write("Extraindo os deputados...") # <-- Escreve um texto qualquer
```

Então, antes de efetivamente construirmos a interface, é fundamental compreender como funcionam os *widgets* utilizados, os valores retornados por eles e como esses valores circulam entre os módulos do projeto, garantindo compatibilidade entre tipos de dados, organização do fluxo da aplicação e escalabilidade das funcionalidades futuras. Alguns exemplos de *widgets* são:

```python
                 # Retorna um valor booleano
input_checkbox = st.checkbox(label="Ativar opção")

                    # Retorna uma lista
input_multiselect = st.multiselect(
    label="Selecione as opções",
    options=["Opção 1", "Opção 2", "Opção 3"]
)

                   # Retorna uma string com o conteúdo inserido
input_text_area = st.text_area("Digite um texto")

st.write(
    f"""
Checkbox: {input_checkbox}

Multiselection: {input_multiselect}

Text Area: {input_text_area}"""
)
```

Considere, por exemplo, que a função `get_deputies()`, apresentada anteriormente, requer: 1) uma `api` (texto) e , opcionalmente, 2) uma lista de inteiros ou de texto (`list[str | int]`). Portanto, durante o desenvolvimento da interface, devemos estar atentos aos tipos de *widgets* utilizados, de modo a que estes tanto recebam quanto retornem estruturas de dados compatíveis com aquelas esperadas pelas funções, sejam elas relacionadas com o ETL ou não. Neste caso, os parâmetros específicos de `get_deputies()` são:

```python
# Trecho de components/sidebar/extract_section.py

#...

st.checkbox( # <- Caixa de seleção
    label="Extract by Legislature?",
    value=False,
    key="dep_legis_enabling",
    width="stretch"
)

dep_selected_legis = st.multiselect( # <- Widget de seleção múltipla
    "Select one or more Legislatures",
    options=list(range(53, 58)),
    width="stretch",
    key="dep_selected_legis",
    format_func=format_legislatures,
    disabled= not st.session_state["dep_legis_enabling"]
)

st.checkbox( # <- Caixa de seleção
    label="Convert to range?",
    value=False,
    width="stretch",
    key="dep_convert_legis_to_period",
    disabled= not st.session_state["dep_legis_enabling"]
)

#...
```

Obviamente, há diversos *widgets* e funções que podem ser explorados. Por esse motivo, reforço a recomendação de consultar a documentação oficial. Dito isso, podemos abordar brevemente outro aspecto do desenvolvimento de interfaces com o Streamlit: a organização dos elementos visuais (em inglês, *layout*). A maneira mais simples de estruturar uma interface web com Streamlit consiste em configurar a página (`st.set_page_config`) e planejar as suas duas regiões principais: a barra lateral, acessível por meio de `st.sidebar`, e a área principal, que compreende todo o espaço restante da interface. Vejamos um exemplo:

```python
st.set_page_config( # <- Função que configura aspectos gerais da página
    page_title="Streamlit para análise exploratória",
    initial_sidebar_state="expanded",
    layout="wide"
)

# Sidebar
with st.sidebar: # <- Todos os elementos indentados nesta secção estarão incluídos na barra lateral

    ## Secção de extração

    ### Input da API
    ### Inputs para get_deputies()
    ### Inputs para get_deputies_expenses()

    ### Botões de extração
    #### Para get_deputies()
    #### Para get_deputies_expenses()

    ## Secção de transformação

    ## Botões
    ### Carregar os dados
    ### Usar os dados de exemplo
    ### Deletar os dados

# Main # <- Basta não estar indentado na barra lateral

## Informações de todos os deputados
### DataFrame completo
### siglaPartido
### siglaUf
### tipoDespesa
### nomeFornecedor

## Informações de deputados específicos
### Informações gerais das despesas
### Despesas por mês
### Principais fornecedores
### Tipos de despesas
```

A elaboração acima (em `Sidebar` e `Main`) constitui uma espécie de esboço estrutural das principais secções e funcionalidades da aplicação. Também é necessário lembrar que tais funcionalidades e visualizações devem estar alinhadas com o objetivo geral do *software* e com as possibilidades oferecidas pelos *endpoints* ou variáveis que podem ser construídas na etapa de transformação dos dados. De uma forma geral, isto ajuda a planejar e a avaliar a viabilidade de cada parte da aplicação, poupando tempo e esforço.

Resumidamente, a construção de uma interface com Streamlit exige compreendermos a interação entre os elementos, o comportamento dos *widgets* mobilizados e a maneira como os dados são recebidos, armazenados, processados e apresentados ao usuário. A partir destas noções iniciais, podemos avançar para alguns recursos que permitem tornar a aplicação mais dinâmica, organizada e interativa.

Nas próximas secções, exploraremos o gerenciamento de estados (em inglês, *session state*) e aprofundaremos o estudo de alguns *widgets* de *layout*. Esses dois grandes conjuntos de recursos formam a base para o desenvolvimento de aplicações mais completas, nas quais a interface apresenta informações, permite que o usuário interaja com elas e que controle diferentes etapas do processamento.

## Reexecução e `st.session_state`

Agora que já conhecemos alguns dos *widgets* disponibilizados pelo *framework*, podemos avançar para uma das suas características mais importantes: o modelo de execução do Streamlit. Diferentemente do que ocorre em muitas aplicações tradicionais, o arquivo principal (**app.py**) é reexecutado integralmente, de cima para baixo, sempre que o usuário realiza uma interação que provoca uma atualização da interface.

Esta particularidade tem implicações importantes para o desenvolvimento, especialmente, no que diz respeito à persistência de variáveis, ao controle do fluxo de execução e à manutenção de informações entre diferentes interações. À primeira vista, este comportamento pode parecer um pouco confuso. Para compreendê-lo melhor, assim como alguns dos problemas que podem surgir, vejamos um exemplo prático:

```python
import streamlit as st

with st.sidebar:

    if st.button("Clique aqui", width="stretch"):

        teste = "Texto de exemplo"

    opcao = st.selectbox("Escolha", ["Opção 1", "Opção 2"])

st.write(teste)
```

Neste exemplo, temos uma variável cuja existência está condicionada à interação com o botão. `teste` só é criada quando o botão é acionado e, consequentemente, deixa de existir nas execuções seguintes provocadas, por exemplo, pela interação com `st.selectbox` — como vimos, a aplicação é reexecutada integralmente a cada interação.

Poderíamos resolver este problema inicializando a variável num bloco `else`? Parcialmente. Evitaríamos que deixasse de estar definida. Mas, ainda perderíamos o valor que anteriormente lhe foi atribuído (`"Texto de exemplo"`). Para contornar este comportamento e preservar informações entre diferentes execuções da aplicação, o Streamlit disponibiliza as variáveis de sessão, acessadas por meio de `st.session_state`:

```python
import streamlit as st

if "teste" not in st.session_state:

    st.session_state["teste"] = None
    
with st.sidebar:

    if st.button("Clique aqui", width="stretch"):

        st.session_state["teste"] = "Texto de exemplo" # <--

    opcao = st.selectbox("Escolha", ["Opção 1", "Opção 2"])

st.write(st.session_state["teste"]) # <--
```

Desta forma, o valor atribuído à variável passa a persistir entre as diferentes interações do usuário, mesmo quando a aplicação é reexecutada. Por este motivo, é uma boa prática centralizar a inicialização das variáveis de sessão logo após as importações e configurações iniciais da aplicação, verificando se cada variável já existe antes de lhe atribuir um valor padrão. Assim, evitamos sobrescrever informações previamente armazenadas e mantemos um controle mais consistente sobre o estado da aplicação:

```python
# app.py

# Imports
import streamlit as st

from config import *
from components.main import render_main_section
from components.sidebar.extract_section import render_extract_section
from components.sidebar.transform_section import render_transform_section
from components.sidebar.data_buttons import render_data_buttons

# Creating dirs
DATA_DIR.mkdir(parents=True, exist_ok=True)
DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)
DATA_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Page configuration
st.set_page_config(
    page_title="Streamlit for Exploratory Analysis",
    initial_sidebar_state="expanded",
    layout="wide"
)

# Checks
defaults = {
    "use_sample": False,

    "data": None,
    "sample_data": None,

    "confirm_deps_extraction": None,
    "confirm_deps_exp_extraction": None,
    "confirm_transformation": None,
    "confirm_data_deletion": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Sidebar
with st.sidebar:

    if not st.session_state["use_sample"]:

        render_extract_section()
        
        render_transform_section()

        st.divider()
    
    render_data_buttons()

# Main
render_main_section()
```

Agora que já conhecemos um pouco de `st.session_state` e alguns dos *widgets* do Streamlit, podemos perguntar: Qual é a melhor maneira de selecionar um período de tempo? Utilizar um *slider* (`st.slider`) ou uma seleção manual (`st.multiselect`)? E, o resultado dessa seleção, deve ser armazenado numa variável local ou na sessão?

A resposta para todas as perguntas é: depende. Quanto à primeira, os dois *widgets* podem ser úteis, mas é possível oferecer as duas formas de seleção utilizando apenas um deles. Quanto às duas últimas, não há uma resposta universal, pois a decisão depende do papel que a variável desempenha no *script* ou no projeto como um todo. Vejamos um exemplo que ilustra tais questões:

```python
# Trecho de components/sidebar/extract_section.py

#...

def format_legislatures(x: int) -> str:
    start_year = 2007 + (x - 53) * 4
    end_year = start_year + 4

    return f"{x}ª ({start_year} – {end_year})"

#...

dep_selected_legis = st.multiselect(
    "Select one or more Legislatures",
    options=list(range(53, 58)),
    width="stretch",
    key="dep_selected_legis", # <- O argumento key, presente na maioria dos widgets, inicializa a variável de sessão automaticamente; então, nós também criamos a variável st.session_state["dep_selected_legis"] neste trecho
    format_func=format_legislatures,
    disabled= not st.session_state["dep_legis_enabling"]
)

st.checkbox(
    label="Convert to range?",
    value=False,
    width="stretch",
    key="dep_convert_legis_to_period",
    disabled= not st.session_state["dep_legis_enabling"]
)

#...
    
# Converting to a period
if st.session_state["dep_convert_legis_to_period"]:

    if st.session_state["dep_legis_enabling"]:

        if dep_selected_legis:

            dep_selected_legis = list(
                range(
                    dep_selected_legis[0],
                    dep_selected_legis[-1] + 1
                )
            )

        else:

            st.toast(
                body=":red[Insert some legislatures!]",
                duration="infinite",
                icon="⚠️"
            )
```

O trecho disponibiliza um campo de seleção múltipla (`st.multiselect`), por meio do qual o usuário pode selecionar uma ou mais legislaturas, compreendidas entre a 53ª e a 57ª. Para facilitar a identificação dos períodos, os valores são apresentados acompanhados dos respectivos anos de vigência na interface, conforme a formatação definida pela função `format_legislatures()`. Essa delimitação temporal justifica-se por os registos de despesas dos deputados estarem disponíveis a partir de 2008, o que restringe o recorte da análise, retrospectivamente, à 53ª legislatura (2007–2011).

Em seguida, a seleção é armazenada em duas variáveis com o mesmo nome, uma local e outra de sessão, cada qual com uma finalidade distinta: a primeira é utilizada em operações que não devem depender diretamente do gerenciamento de estado do *framework*, enquanto a segunda funciona como mecanismo de inicialização da primeira (ver **extract_section.py**, linhas 45–106). Essa abordagem permite contornar algumas particularidades do modelo de reexecução do Streamlit, especialmente, no que diz respeito à persistência e à inicialização de variáveis entre diferentes interações do usuário.

Em seguida, temos a opção de converter as legislaturas selecionadas num intervalo contínuo, controlado por uma caixa de seleção (`st.checkbox`). Quando a conversão é habilitada, o código verifica se a seleção de legislaturas não está vazia e, em caso positivo, substitui os valores selecionados por uma lista com todos os números inteiros entre a primeira e a última legislatura selecionada, incluindo os extremos (`dep_selected_legis[-1] + 1`). Caso nenhuma legislatura tenha sido escolhida, o *script* exibe uma notificação de alerta na interface (`st.toast`), solicitando o preenchimento do campo.

No desenvolvimento de *software*, mecanismos de controle de estado (*state*, *cache*, etc.) são comuns e frequentemente combinados com tratamentos de erro, como aqueles destinados a lidar com execuções fora de ordem, variáveis inexistentes ou valores inválidos. Trata-se, em última análise, de um exercício contínuo de aplicação da lógica de programação. Por exemplo, não faz sentido disponibilizar determinadas funcionalidades se os dados ainda não tiverem sido carregados:

```python
# Trecho de components/sidebar/extract_section.py

#...

dep_enabling = ( # <- Variável que assegura a habilitação do botão "Extract deputies" a partir do checkbox + valores válidos selecionados
    (st.session_state["dep_legis_enabling"] and not dep_selected_legis)
)

#...

if st.button(
    label="Extract deputies",
    width="stretch",
    disabled=dep_enabling, # Argumento que habilita ou não o widget a depender do booleano fornecido
    type="primary"
):

#...
```

Em poucas palavras, compreender como o Streamlit gerencia o estado da aplicação é especialmente importante, tanto por estarmos trabalhando num projeto modularizado, que envolve diferentes etapas de um processo de ETL, quanto por se tratar de um aspecto relevante para o entendimento geral do *framework*. Caso contrário, as nossas variáveis podem perder os seus valores anteriores ou nem sequer existir em determinadas execuções, tanto num mesmo *script* quanto entre arquivos distintos.

Recomendo, portanto, ter sempre em mente o papel de `st.session_state` como um dos principais recursos nativos do *framework* para contornar estas dificuldades, permitindo-nos preservar informações relevantes entre as reexecuções, como seleções do usuário, parâmetros de processamento e resultados intermédios — ainda que apresente limitações conforme a complexidade do projeto aumenta.

## *Widgets* de *layouts*

Além dos *widgets* responsáveis pela entrada de dados e pela interação direta com o usuário, o Streamlit disponibiliza um conjunto de componentes voltados para a organização e disposição dos elementos na interface. Esses recursos, geralmente chamados de *layouts*, permitem agrupar componentes relacionados, distribuir informações por diferentes regiões da página e estabelecer uma hierarquia visual mais clara para a aplicação. O seu uso também é consideravelmente importante à medida que o projeto cresce e passa a reunir diferentes funcionalidades, formulários, tabelas e visualizações numa mesma página (ou mais).

Entre os principais recursos, podemos destacar `st.container()`, `st.columns()`, `st.expander()`, `st.tabs()` e o próprio `st.sidebar()` — diferentemente dos demais, `st.columns()` e `st.tabs()` podem ser utilizados sem a estrutura `with`, permitindo acessar de forma direta os elementos retornados por essas funções. Embora apresentem comportamentos e finalidades distintas, todos contribuem para a organização da interface e para a melhoria da experiência de navegação.

Por exemplo, `st.container()` possibilita agrupar diferentes elementos da interface numa mesma região, funcionando como um espaço delimitado no qual podemos inserir outros *widgets*, textos, tabelas e gráficos. Já `st.expander()` permite organizar elementos em painéis expansíveis, sendo especialmente útil para apresentar informações complementares ou disponibilizar funcionalidades que não precisam de permanecer sempre visíveis. Eis um exemplo de utilização destes dois *widgets*:

```python
# Trecho de components/sidebar/extract_section.py

#...

with st.expander( # <- Painel expansível
    label="*Regarding the extraction of deputies' expenses*",
    expanded=False,
    width="stretch"
):

    with st.container( # <- Container, um espaço delimitado
        border=False,
        gap="small",
        vertical_alignment="center",
        horizontal_alignment="center",
        width="stretch"
    ):

        # Legislature parameters
        st.checkbox(
            label="Extract by Legislature?",
            value=False,
            width="stretch",
            key="dep_exp_legis_enabling"
        )

#...
```

{% include figure.html filename="pt-or-streamlit-para-analise-exploratoria-de-dados-01.png" alt="Interface da aplicação com parâmetros de extração expandidos na barra lateral e com um texto informativo no centro da aplicação." caption="Figura 1. Interface da aplicação com parâmetros de extração expandidos." %}

Como se pode perceber, estes componentes podem ser combinados e aninhados, permitindo construir estruturas mais elaboradas sem necessariamente recorrer a HTML (*HyperText Markup Language*; em português Linguagem de Marcação de Hipertexto) ou CSS (*Cascading Style Sheets*; em português, Folhas de Estilo em Cascata). Esta flexibilidade permite adaptar a interface às necessidades de cada funcionalidade, mantendo uma estrutura relativamente simples e legível no código.

Também importa referir que a escolha dos componentes não deve ser orientada apenas por questões estéticas, pois influencia a maneira como o usuário compreende as informações, identifica funcionalidades e navega pela aplicação. Sendo assim, é interessante pensar na disposição dos elementos considerando a sua relação lógica, a frequência de utilização e a importância para o objetivo geral do *software*. Vejamos um caso mais explícito cuja construção da interface se preocupou mais com a usabilidade do que a com estética do programa:

```python
# Trecho de components/main.py

#...

if st.session_state["select_deputies_enabling"] and names:

    for i in range(0, len(names), 2):

        cols = st.columns(2, gap="small")

        for j in range(2):

            if i + j >= len(names):
                continue

            name = names[i + j]

            deputy_df = filter_by_subject(df, name)

            if not isinstance(deputy_df, pd.DataFrame):
                st.warning(deputy_df)
            
            elif deputy_df.empty:

                st.warning(
                    f"No matching record was found for deputy {name} in the local database. Please verify the data integrity."
                )

            elif deputy_df[
                ["siglaPartido", "urlFoto", "uri"]
            ].isna().all().any():

                st.warning(
                    f"An error occurred while retrieving information for deputy {name}. Please check the data integrity."
                )

            else:

                with cols[j]:

                    with st.container(
                        border=True,
                        vertical_alignment="top",
                        height=350,
                        gap="small"
                    ):

                        political_party, image_link, uri = (
                            deputy_df["siglaPartido"].iloc[0],
                            deputy_df["urlFoto"].iloc[0],
                            deputy_df["uri"].iloc[0]
                        )

                        with st.container(horizontal_alignment="center"):

                            st.image(
                                image=image_link,
                                caption=f"[{name} ({political_party})]({uri})",
                                link=image_link,
                                width=180
                            )

                        if (
                            deputy_df[list(EXPENSES_COLUMNS.keys())].isna().all().any()
                        ):
                            st.info("No expense data!")
                            continue

                        with st.expander(
                            label="Financial overview",
                            expanded=st.session_state["expand_charts"],
                            width="stretch"
                        ):

                            metrics = calculate_total_expenses(data=deputy_df)
                            
                            for column, values in metrics.items():

                                with st.container(border=True, gap="xsmall"):

                                    with st.container(
                                        border=False,
                                        horizontal=True,
                                        gap="xxsmall"
                                    ):
                                    
                                        st.write(f":blue[**{column}**]")

                                        st.text(
                                            body="",
                                            help=f"{EXPENSES_COLUMNS.get(column)} Source: {API_DOC}."
                                        )

                                    col1, col2 = st.columns(2)

                                    col1.metric(
                                        ":violet[Positive]",
                                        f":green[{values['Positive']}]"
                                    )

                                    col2.metric(
                                        ":violet[Negative]",
                                        f":red[{values['Negative']}]"
                                    )

                                    col3, col4 = st.columns(2)

                                    col3.metric(
                                        ":violet[Balance]",
                                        f":green[{values['Balance']}]" if "-" not in values['Balance'] else f":red[{values['Balance']}]"
                                    )
                                    
                                    col4.metric(
                                        ":violet[Absolute Total]",
                                        f":green[{values['Absolute Total']}]" if "-" not in values['Absolute Total'] else f":red[{values['Absolute Total']}]"
                                    )

#...
```

{% include figure.html filename="pt-or-streamlit-para-analise-exploratoria-de-dados-02.png" alt='Interface da aplicação exibindo os deputados Eduardo Bolsonaro, Glauber Braga, Maria do Rosário e Abílio Santana, além das visualizações expansíveis "panorama das finanças", "despesas por mês" e "principais fornecedores".' caption="Figura 2. Exemplo das visualizações disponíveis após a seleção de deputados." %}

O que temos é a construção dinâmica de uma interface destinada à apresentação individualizada dos dados dos deputados federais. Caso a condição que inicia o bloco seja verdadeira, o *script* percorre a lista de deputados em iterações que avançam de dois em dois elementos (`range(0, len(names), 2)`), criando, a cada iteração, uma estrutura de duas colunas por meio de `st.columns(2)`. Desta forma, os deputados são organizados em pares e distribuídos horizontalmente na interface.

Em seguida, um segundo laço percorre as duas posições disponíveis em cada par, verificando se ainda existem nomes na lista, a fim de evitar acessos fora dos limites. Para cada deputado, a função `filter_by_subject()` recupera os respectivos registos no *DataFrame* principal, permitindo que as informações sejam processadas individualmente.

Desde que a coluna especificada em `subject_column` exista no *DataFrame*, que a filtragem retorne pelo menos um registo e que os campos **siglaPartido**, **urlFoto** e **uri** contenham dados válidos, o *script* prossegue com a construção do *card* (em português, cartão) individual do deputado. Para isso, utiliza um *container* com bordas, altura fixa e alinhamento vertical, no qual são exibidos a fotografia, o nome, a sigla de partido político e um *link* para o registo na API da Câmara dos Deputados.

Quando há dados de despesas, disponibilizamos uma secção expansível com um panorama financeiro do parlamentar. Nesta, a função `calculate_total_expenses()` retorna os indicadores financeiros para cada categoria de despesa e os resultados são percorridos dinamicamente por meio de outro laço, que cria *containers* individuais para cada categoria, apresenta a sua identificação e disponibiliza os indicadores em `st.metric`, organizados em duas colunas por linha. A formatação visual diferencia valores positivos e negativos por meio de cores (por exemplo, `f":green[variavel]"`), enquanto o saldo e o total absoluto recebem uma identificação cromática condicionada à presença de sinal negativo.

Em outras palavras, a interface não depende de uma estrutura previamente definida para cada deputado ou categoria de despesa: os seus elementos são construídos em tempo de execução a partir dos dados disponíveis, permitindo que a quantidade de cartões, categorias e indicadores apresentados varie conforme os resultados da extração e as configurações selecionadas pelo usuário — e, como os gráficos do Streamlit permitem interação e redimensionamento, incluindo a aplicação de *zoom*, não há grandes problemas caso ocupem espaços relativamente pequenos na hierarquia do *layout*.

## Funções de "renderização"

Já que estamos discutindo modularização, separação de responsabilidades e formas de evitar que o **app.py** se transforme num arquivo monolítico com mais de mil linhas, podemos incorporar blocos inteiros de construção da interface do Streamlit em funções genéricas e reutilizá-las em diferentes *scripts*, inclusive no próprio **app.py**:

```python
# Trecho de app.py

# Sidebar
with st.sidebar:

    if not st.session_state["use_sample"]:

        render_extract_section()
        
        render_transform_section()

        st.divider()
    
    render_data_buttons()

# Main
render_main_section()
```

Convencionei utilizar o prefixo 'render_' para nomear estas funções, mas é apenas uma escolha de nomenclatura. O importante é que cada função encapsule a lógica de construção de uma determinada secção da interface, permitindo que seja chamada sempre que necessário.

Uma maneira simples de compreender esta abordagem é desenvolver inicialmente a lógica num único *script* e, posteriormente, organizá-la em funções transferindo-as, se necessário, para arquivos específicos. Veja, por exemplo, uma das funções utilizadas no **app.py**:

```python
# Trecho de components/main.py

#...

def render_main_section():

    if st.session_state["use_sample"]:

        render_data_visualization(df=st.session_state["sample_data"])

    else:

        if st.session_state["data"] is None:

            st.info(
                body="To proceed with the analysis, you first need to extract and transform the data (or use the sample CSV)."
            )

        elif st.session_state["data"].empty:

            st.warning(
                body="The Dataframe is empty!"
            )

        else:

            render_data_visualization(df=st.session_state["data"])
```

Ou seja, as funções de 'renderização' permitem encapsular blocos de construção da interface em unidades reutilizáveis, contribuindo para a organização do projeto e para a separação de responsabilidades. Em vez de concentrar toda a lógica de construção da interface em **app.py**, podemos distribuir essas responsabilidades entre diferentes arquivos e importar apenas as funções necessárias. Perceba que seguimos fiéis à máxima que atravessa toda a nossa discussão: tornar o código mais organizado, facilitar a sua manutenção e reutilizar componentes da interface em diferentes partes da aplicação.

## Um panorama da aplicação de exemplo

Vejamos, por fim, o exemplo que acompanhou esta lição, a fim de sintetizar as potencialidades do Streamlit aplicadas à análise de dados. O fluxo geral da aplicação consiste em duas possibilidades: realizar o processo de extração, transformação e carregamento dos dados, por meio das respectivas secções e do botão destinado ao carregamento, ou utilizar diretamente o conjunto de dados de exemplo (em inglês, *sample data*). Independentemente da opção escolhida, a aplicação disponibiliza as mesmas visualizações, tanto para a análise geral dos deputados quanto para a exploração individualizada dos seus dados:

{% include figure.html filename="pt-or-streamlit-para-analise-exploratoria-de-dados-03.png" alt="Na barra lateral, secções não expandidas e três botões para gerenciar os dados do programa. No centro da interface, um texto informativo." caption="Figura 3. Tela inicial do programa." %}

A nossa tela inicial apresenta apenas a barra lateral, na qual estão dispostos os *widgets* responsáveis pela extração, transformação e gerenciamento dos dados utilizados, incluindo a opção que permite definir se serão utilizados os dados provenientes do processo de ETL ou os dados de exemplo. Na área central da interface, há apenas um texto informativo que orienta o usuário a realizar a extração dos dados ou a utilizar o conjunto de dados de exemplo.

{% include figure.html filename="pt-or-streamlit-para-analise-exploratoria-de-dados-04.png" alt="Na barra lateral, a secção de extração expandida e três botões para gerenciar os dados do programa. No centro da interface, um texto informativo." caption="Figura 4. Secção de extração expandida." %}

Na Figura 4, vemos a secção de extração expandida, que contém uma segunda secção expansível, destinada às configurações específicas das funções de coleta (`get_deputies()` e `get_deputies_expenses()`). Ainda dentro da secção principal, observa-se o botão *Extract deputies* (em português, Extrair deputados) habilitado, o que está de acordo com o funcionamento da API e da função implementada: quando nenhum parâmetro é informado, são extraídos os dados referentes aos deputados em exercício.

{% include figure.html filename="pt-or-streamlit-para-analise-exploratoria-de-dados-05.png" alt='No centro da interface: uma secção expansível com os parâmetros de visualização dos dados e um container que reúne algumas visualizações, como o "DataFrame completo".' caption="Figura 5. Visualização geral dos deputados." %}

Na Figura 5, temos a opção *sample data* habilitada, o que faz com que as secções expansíveis de extração e transformação sejam ocultadas e os dados de todos os deputados presentes no conjunto de exemplo sejam carregados diretamente na área central da interface. Os gráficos disponíveis nesta secção têm como objetivo contabilizar as ocorrências, em valores absolutos e proporcionais, de quatro variáveis: **siglaPartido**, **siglaUf**, **tipoDespesa** e **nomeFornecedor**.

- Para visualizar os gráficos de todos os deputados, expanda as respectivas secções.

- Para visualizar as despesas individualmente, marque a opção **Select deputies?** (em português, Selecionar deputados?) e selecione os parlamentares desejados na caixa **Select some deputies** (em português, selecione alguns deputados).

> Nota: `Expand charts?` expande todas as secções que contêm gráficos, tornando o seu conteúdo visível tanto na visualização geral quanto na individual.

{% include figure.html filename="pt-or-streamlit-para-analise-exploratoria-de-dados-06.png" alt='Interface da aplicação exibindo os deputados Hugo Motta, Carla Zambelli, Bia Kicis e Kim Kataguiri, além das visualizações expansíveis "panorama das finanças", "despesas por mês" e "principais fornecedores".' caption="Figura 6. Visualização das despesas dos deputados." %}

Na Figura 6, observamos o resultado após habilitarmos o *checkbox* (em português, caixa de seleção) destinado à seleção de deputados e inserirmos os parlamentares desejados. A partir desta seleção, a interface apresenta um panorama das finanças dos deputados, contemplando as variáveis **valorDocumento**, **valorGlosa** e **valorLiquido**, além da distribuição temporal dos gastos, dos principais fornecedores e dos respectivos tipos de despesa.

A partir destes gráficos, podemos pesquisar se a dinâmica das despesas dos deputados está relacionada com os tipos de gastos realizados ou com os fornecedores envolvidos. Com isto, podemos formular questões mais imediatas como: Quantas glosas ocorrem para cada deputado? Que tipos de despesa estão mais associados a essas ocorrências? Há fornecedores ou categorias de gastos que apresentam uma maior incidência de glosas?

Posteriormente, também poderíamos avançar para questões de natureza mais sociológica, como por exemplo: Como se configuram as redes económicas mobilizadas por parlamentares com perfis distintos? Como as trajetórias e carreiras políticas se associam às formas de utilização das cotas parlamentares? 

Naturalmente, para responder às questões mencionadas, são necessários elementos complementares, tanto no que diz respeito aos dados quanto aos procedimentos de processamento e análise. Não obstante, estas são algumas das possibilidades de pesquisa que as visualizações disponibilizadas pela aplicação permitem explorar ou, ao menos, suscitar.

## Considerações finais

Esta lição procurou demonstrar que aplicações relativamente simples ou intermédias são suficientes para evidenciar o potencial do Streamlit para pesquisas em Humanidades Digitais. A ferramenta permite tanto a exploração inicial dos dados — favorecendo a formulação de perguntas de pesquisa — quanto sua aplicação em investigações mais estruturadas, como estudos que utilizam métodos computacionais para análise de grandes volumes de dados ([*Visual and Narrative Patterns of Online Misogyny: A Computer Vision Analysis of Telegram Chats*](https://doi.org/10.31235/osf.io/wvn9e_v1)) (em inglês).

Evidentemente, aplicações desta natureza dependem da disponibilidade de dados. Logo, o pesquisador ou investe na sua produção ou recorre a dados secundários. Neste último caso, o fundamental é adequar a pergunta e os objetivos da pesquisa às características do material disponível, além de se posicionar criticamente em relação às fontes utilizadas. No caso da aplicação apresentada, um exercício relevante consistiria, justamente, em pesquisar os aspectos técnicos, sociais e políticos envolvidos na criação e manutenção dos Dados Abertos da Câmara dos Deputados.

Outra limitação refere-se ao próprio *framework*, visto que o Streamlit foi concebido para o desenvolvimento ágil e relativamente simplificado de aplicações interativas. Por isso, a sua adequação tende a diminuir à medida que aumentam as exigências técnicas do projeto: cenários que envolvem um grande volume de acessos simultâneos, bancos de dados mais robustos — sejam eles relacionais, não relacionais ou inseridos em contextos de *Big Data* (em português, grandes volumes de dados) —, demandas elevadas de segurança, estruturas sofisticadas de paginação ou sistemas avançados de gerenciamento de estados tendem a tornar outras tecnologias mais adequadas.

Por fim, deixo aqui uma das recomendações mais úteis (e simples) para quem desenvolve *software*: use a sua própria aplicação. Desta forma, tornam-se mais evidentes os ajustes necessários, como melhorias de lógica, reelaboração do *design* da interface, inclusão de mensagens de suporte (argumento `help`) ou notificações de *feedback* para o usuário [^7].

### Uso de inteligência artificial

Durante o desenvolvimento da lição foi utilizada a ferramenta de inteligência artificial generativa [ChatGPT](https://chatgpt.com/) (GPT-6) para auxiliar na revisão e avaliação dos códigos apresentados, bem como na revisão textual do documento, incluindo correções ortográficas, gramaticais e de concordância.

A ferramenta não teve contato direto com os dados dos deputados, nem acesso aos arquivos locais ou autonomia para executar tarefas — não tendo sido aplicada, portanto, de maneira agêntica. Por isso, o seu papel restringiu-se ao de ferramenta auxiliar. A seleção, revisão, validação e implementação dos códigos, assim como a elaboração e aprovação da versão final do texto, permanecem sob responsabilidade do autor, que reconhece e assume a responsabilidade pelas fragilidades e lacunas presentes em ambas as dimensões da lição.

## Referências

Sommerville, Ian, "Projeto de arquitetura", in *Engenharia de software* 9 (São Paulo, Addison Wesley), 3 ago. 2010a. Disponível em: https://www.facom.ufu.br/~william/Disciplinas%202018-2/BSI-GSI030-Engenharia*software*/Livro/engenharia*software*Sommerville.pdf.
 
Sommerville, Ian, "Reúso de software", in *Engenharia de software* 9 (São Paulo, Addison Wesley), 3 ago. 2010b.  Disponível em: https://www.facom.ufu.br/~william/Disciplinas%202018-2/BSI-GSI030-Engenharia*software*/Livro/engenharia*software*Sommerville.pdf.

STREAMLIT, *Basic concepts of Streamlit - Streamlit Docs*, 2026. Disponível em: https://docs.streamlit.io/.

Turkel, William J. e Adam Crymble, "Reutilização de código e modularidade em Python", traduzido por Felipe Lamarca, *Programming Historian em português* 1 (2021). Disponível em: https://programminghistorian.org/pt/licoes/reutilizacao-codigo-modularidade-python. 


## Notas de fim

[^1]: Como *[Crowdsourced-Data Normalization with Python and Pandas](https://programminghistorian.org/en/lessons/crowdsourced-data-normalization-with-pandas)*, *[Manipular strings com Python](https://programminghistorian.org/pt/licoes/manipular-strings-python)* e *[Reutilização de código e modularidade em Python](https://programminghistorian.org/pt/licoes/reutilizacao-codigo-modularidade-python)*.

[^2]: Estruturas genéricas que agregam classes, objetos, componentes e funções (Sommerville, 2010b).

[^3]: Pode-se mencionar, por exemplo, a arquitetura em camadas (em inglês, *layers*). Aqui, as funcionalidades são divididas de forma a que uma camada se relacione diretamente apenas com as suas camadas antecedentes (Sommerville, 2010a). Isto é, se a 'camada A' vem antes de 'camada B', então 'B' 'só depende dos recursos e serviços oferecidos pela camada imediatamente abaixo dela ['A']' (Sommerville, 2010a, p. 109).

[^4]: A escolha dos *outputs* (em português, resultados) em formato .csv deveu-se ao interesse em reunir o resultado do ETL num arquivo tabular, mais comum e simples de reutilizar noutros *softwares* do que um .json.

[^5]: É claro que a boa delimitação do *software* é uma atividade fundamental e anterior a essas discussões (embora esta definição também possa evoluir conforme o desenvolvimento).

[^6]: Neste sentido, destaco que os valores ausentes ('NA'/'NaN') e os dados não numéricos foram desconsiderados nas análises e operações estatísticas. Assim, os resultados refletem apenas os registos com informações válidas, sem atribuir automaticamente valor zero aos dados ausentes, preservando a distinção entre ausência de informação e valores efetivamente nulos.

[^7]: Além disso, importa testar recursos básicos de acessibilidade nas aplicações desenvolvidas.
