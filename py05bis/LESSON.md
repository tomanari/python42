# Aula — Ambientes, dependências e organização de pacotes Python

## Mapa do assunto

```text
Projeto Python
├── Ambiente de execução
│   └── venv
├── Dependências externas
│   ├── pip / requirements.txt
│   └── Poetry / pyproject.toml / poetry.lock
├── Configuração
│   ├── variáveis de ambiente
│   └── .env / python-dotenv
└── Organização do código
    ├── módulos
    ├── pacotes / __init__.py
    ├── imports absolutos e relativos
    └── dependências circulares
```

## 1. Cenário: dois projetos Python na mesma máquina

Imagine que você tenha dois projetos. O Projeto A precisa da versão 1 de uma biblioteca e o Projeto B precisa da versão 2. Se ambos instalarem suas bibliotecas no Python global, uma atualização feita para um projeto pode quebrar o outro.

### O que quebra

O interpretador e os pacotes ficam compartilhados. Ao atualizar uma dependência global, os dois projetos podem passar a usar a versão nova, mesmo que apenas um deles precise dela.

### Por que isso acontece

Por padrão, o Python procura pacotes em diretórios associados à instalação ativa. Sem isolamento, projetos diferentes podem compartilhar o mesmo local de instalação.

### Nome técnico: ambiente virtual

Um ambiente virtual cria uma instalação isolada para os pacotes de um projeto. O exercício 0 usa `sys.prefix` e `sys.base_prefix` para identificar se o interpretador está dentro de um ambiente virtual.

- `sys.executable`: caminho do executável Python em uso.
- `sys.prefix`: prefixo da instalação ativa.
- `sys.base_prefix`: prefixo da instalação Python de base.
- `site.getsitepackages()`: diretórios de pacotes do ambiente.
- `site.getusersitepackages()`: diretório de pacotes do usuário.

Criação e ativação no Linux:

```bash
python3 -m venv lab_env
source lab_env/bin/activate
```

Desativação:

```bash
deactivate
```

O ambiente virtual isola principalmente os pacotes Python. Ele não é uma máquina virtual e não isola o sistema operacional, o kernel ou todos os programas externos.

## 2. Cenário: outra pessoa precisa instalar as mesmas bibliotecas

O projeto usa `pandas` e `numpy`. Outra pessoa clona o repositório e precisa saber o que instalar.

### O que quebra

Sem uma declaração de dependências, cada pessoa pode instalar bibliotecas diferentes ou esquecer alguma delas. O programa pode funcionar em uma máquina e falhar em outra.

### Por que isso acontece

O código-fonte não registra automaticamente quais bibliotecas externas são necessárias nem quais versões foram usadas.

### Nome técnico: gerenciamento de dependências

O exercício 0 apresenta duas formas:

**pip e requirements.txt**

```bash
pip install -r ex0/requirements.txt
```

O `requirements.txt` lista os pacotes e, opcionalmente, restrições de versão. O pip instala as dependências descritas ali.

**Poetry e pyproject.toml**

```bash
poetry install
poetry run python ex0/loading.py
```

O `pyproject.toml` centraliza metadados e dependências do projeto. O `poetry.lock`, quando gerado e versionado, registra as versões resolvidas para instalações reproduzíveis.

Atenção: declarar uma faixa de versões não é o mesmo que fixar uma versão exata. O lockfile é importante quando se quer reproduzir a resolução de dependências.

## 3. Cenário: uma aplicação precisa acessar banco de dados e API

Imagine que a aplicação precise de uma URL de banco e uma chave de API. Colocar esses valores diretamente no código é perigoso.

### O que quebra

Se uma chave real for enviada ao Git, ela pode ficar disponível para outras pessoas que tenham acesso ao repositório. Mesmo apagar a linha depois não garante que o segredo desapareça do histórico.

### Por que isso acontece

Código-fonte e configuração têm responsabilidades diferentes. O código descreve o comportamento; a configuração fornece valores específicos de cada ambiente.

### Nome técnico: variáveis de ambiente e arquivo .env

O exercício 1 usa `python-dotenv` para carregar um arquivo `.env`.

Exemplo:

```env
MATRIX_MODE=development
DATABASE_URL=postgresql://localhost:5432/app
API_KEY=uma-chave-local
LOG_LEVEL=DEBUG
ZION_ENDPOINT=https://example.com/api
```

Leitura:

```python
import os

mode = os.getenv("MATRIX_MODE", "development")
```

- `os.getenv()` lê uma variável de ambiente.
- O segundo argumento é o valor padrão, caso ela não exista.
- `load_dotenv()` carrega as variáveis do arquivo `.env`.
- Variáveis definidas no ambiente do processo têm prioridade por padrão sobre valores já existentes, pois `load_dotenv()` não sobrescreve variáveis existentes sem `override=True`.

O `.env` real deve ficar no `.gitignore`. O `.env.example` pode ser versionado com nomes das variáveis e valores fictícios.

Variáveis de ambiente são melhores do que segredos hardcoded no código, mas não são um cofre inviolável. Processos com permissões suficientes podem inspecioná-las; logs, dumps e configurações incorretas também podem expô-las.

## 4. Cenário: o código começa a crescer

Um único arquivo com todas as funções fica difícil de manter. Você separa as funções por responsabilidade.

### O que quebra

Ao separar arquivos, uma função deixa de estar no mesmo espaço de nomes de quem precisa utilizá-la. É necessário importar o módulo ou o objeto correto.

### Por que isso acontece

Cada arquivo `.py` é um módulo. Uma pasta organizada como pacote permite agrupar módulos e definir uma interface de acesso.

### Nome técnico: módulos, pacotes e __init__.py

- **Módulo:** um arquivo Python, como `elements.py`.
- **Pacote:** uma estrutura de módulos em diretório.
- **`__init__.py`:** arquivo de inicialização do pacote; também pode definir o que a interface do pacote disponibiliza.

No exercício 2:

```python
import alchemy

alchemy.create_air()
```

Isso funciona porque `alchemy/__init__.py` importa `create_air`.

Já `alchemy.create_earth()` não está disponível pela interface, porque `create_earth` não foi importada no `__init__.py`.

Isso não torna a função privada nem impede seu acesso por outro caminho:

```python
from alchemy.elements import create_earth
```

A distinção importante é entre **existir dentro de um módulo** e **ser exposto diretamente pela interface do pacote**.

`__all__` documenta os nomes destinados à exportação em operações como `from package import *`; ele não é um mecanismo de segurança.

## 5. Cenário: uma fórmula precisa de funções que estão em outros módulos

A poção de cura precisa de terra e ar. A poção de força precisa de fogo e água. Esses elementos estão em módulos diferentes.

### O que quebra

Sem imports, `potions.py` não conhece os nomes `create_earth`, `create_air`, `create_fire` e `create_water`.

### Por que isso acontece

Cada módulo tem seu próprio espaço de nomes. Um nome definido em outro arquivo não aparece automaticamente no módulo atual.

### Nome técnico: imports absolutos e relativos

Import absoluto:

```python
from elements import create_fire
```

O caminho parte do módulo de nível superior disponível no contexto de execução.

Import relativo:

```python
from .elements import create_air
from ..potions import strength_potion
```

- `.` representa o pacote atual.
- `..` representa o pacote pai.

No exercício 3, `recipes.py` está dentro de `alchemy/transmutation/`. Ele importa elementos e poções que estão em outros níveis da estrutura.

Prefira imports absolutos quando o caminho completo do pacote deixa a origem clara. Imports relativos são úteis para dependências internas de um pacote e facilitam mover o pacote como uma unidade.

## 6. Cenário: dois módulos precisam um do outro

O livro de feitiços precisa do validador para verificar ingredientes. O validador precisa do livro para descobrir quais ingredientes são permitidos.

### O que quebra

Se `light_spellbook.py` importa `light_validator.py` no topo e o validador importa o livro no topo, Python começa a carregar um módulo, entra no outro e tenta acessar o primeiro antes de sua inicialização terminar.

### Por que isso acontece

Python registra o módulo no processo de importação antes de executar todo o seu conteúdo. Durante o ciclo, o segundo módulo encontra o primeiro parcialmente inicializado. Um nome necessário pode ainda não ter sido definido.

### Nome técnico: dependência circular

A solução do livro claro move o import do livro para dentro da função de validação:

```python
def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients
    ...
```

Isso adia a importação até a chamada da função. Quando a função é executada, a inicialização dos módulos já terminou.

O livro escuro demonstra o problema: os dois módulos importam um ao outro no nível superior e a importação falha.

Outras soluções arquiteturais possíveis incluem extrair a lista de ingredientes permitidos para um terceiro módulo independente ou reorganizar responsabilidades para que apenas um módulo conheça o outro.

## 7. O que você precisa saber explicar na avaliação

1. Por que criar um ambiente virtual para cada projeto?
2. Qual a diferença entre `sys.prefix` e `sys.base_prefix`?
3. Qual é a função de `requirements.txt`, `pyproject.toml` e `poetry.lock`?
4. Como `pip` e Poetry instalam dependências?
5. Qual a diferença entre variável de ambiente e constante hardcoded?
6. Por que `.env` deve estar no `.gitignore`, mas `.env.example` pode ser versionado?
7. Qual a diferença entre módulo e pacote?
8. O que o `__init__.py` faz?
9. Por que `alchemy.create_earth()` não funciona, embora a função exista em `alchemy/elements.py`?
10. Qual a diferença entre `import alchemy`, `from alchemy import create_air` e `from alchemy.elements import create_earth`?
11. Quando usar import absoluto e relativo?
12. O que é uma dependência circular?
13. Por que um import dentro de uma função pode evitar o ciclo?
14. Por que o grimoire escuro falha durante a importação?

## 8. Como validar o projeto

Execute os scripts a partir da raiz do repositório:

```bash
python3 ex0/construct.py
python3 ex0/loading.py
python3 ex1/oracle.py
python3 ft_alembic_0.py
python3 ft_alembic_1.py
python3 ft_distillation_0.py
python3 ft_transmutation_0.py
python3 ft_kaboom_0.py
python3 ft_kaboom_1.py
```

Instale as ferramentas de validação no ambiente de desenvolvimento e execute:

```bash
flake8 .
mypy .
```

Os exercícios incluem comportamentos de falha intencionais. Em particular, `ft_kaboom_1.py` deve falhar em tempo de execução. O teste do exercício 2 usa `getattr` para demonstrar a ausência do atributo sem introduzir um erro estático de acesso direto.

Para a entrega real, não versione `lab_env/` nem `ex1/.env`.
