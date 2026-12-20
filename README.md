<h1 align="center">Workout API</h1>

<p align="center">
  <strong>API REST para gestão de competições de CrossFit: atletas, categorias e centros de treinamento, construída com FastAPI.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python_3.14-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.14">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/SQLAlchemy_2-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy 2">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge&logo=uv&logoColor=white" alt="uv">
  <img src="https://img.shields.io/badge/Ruff-D7FF64?style=for-the-badge&logo=ruff&logoColor=black" alt="Ruff">
</p>

<p align="center">
  <a href="#️-como-rodar-localmente"><strong>⚙️ Rodar localmente</strong></a> ·
  <a href="#-decisões-técnicas-e-aprendizados"><strong>🧠 Decisões técnicas</strong></a> ·
  <a href="#-próximos-passos"><strong>🚀 Próximos passos</strong></a>
</p>

> 🚧 **Projeto em desenvolvimento.** A estrutura, o ambiente e o modelo de dados de atletas estão prontos. As rotas estão sendo implementadas uma entidade por vez.

---

## 📌 Sumário

- [📌 Sumário](#-sumário)
- [💡 Sobre o projeto](#-sobre-o-projeto)
- [✨ Funcionalidades](#-funcionalidades)
- [🛠 Tecnologias e por que usei cada uma](#-tecnologias-e-por-que-usei-cada-uma)
- [🧱 Arquitetura](#-arquitetura)
- [⚙️ Como rodar localmente](#️-como-rodar-localmente)
  - [Pré-requisitos](#pré-requisitos)
  - [Passo a passo](#passo-a-passo)
  - [Variáveis de ambiente](#variáveis-de-ambiente)
- [📡 Endpoints da API](#-endpoints-da-api)
- [🧪 Testes e qualidade de código](#-testes-e-qualidade-de-código)
- [🧠 Decisões técnicas e aprendizados](#-decisões-técnicas-e-aprendizados)
- [🚀 Próximos passos](#-próximos-passos)

---

## 💡 Sobre o projeto

A **Workout API** é uma API assíncrona para gerenciar competições de CrossFit, com cadastro de atletas, categorias e centros de treinamento. O esquema relacional é propositalmente enxuto, para concentrar o foco nos fundamentos do desenvolvimento de APIs modernas em Python.

O projeto nasceu como desafio da **DIO** e foi além do enunciado original ao adotar ferramentas atuais de mercado: gerenciamento de dependências com **uv**, lint e formatação com **Ruff** (incluindo regras de segurança) e organização do código **por domínio**.

---

## ✨ Funcionalidades

- [x] Estrutura organizada por domínio
- [x] Modelo de dados de atletas com SQLAlchemy 2 (mapeamento tipado)
- [x] Configuração por variáveis de ambiente com `pydantic-settings`
- [x] Ambiente reproduzível com `uv` (lockfile) e banco em Docker
- [ ] Cadastro de atletas (`POST /athletes`), em construção
- [ ] Listagem, consulta, atualização e remoção de atletas
- [ ] Categorias e centros de treinamento, com relacionamentos
- [ ] Migrações de banco com Alembic
- [ ] Filtros e paginação na listagem
- [ ] Tratamento padronizado de erros (ex.: CPF duplicado)

**Regras de negócio**
- O CPF e o nome do atleta são únicos.
- Peso e altura devem ser valores positivos.
- A data de criação dos registros é gerada pelo próprio banco.

---

## 🛠 Tecnologias e por que usei cada uma

| Tecnologia | Uso no projeto | Por quê |
|---|---|---|
| Python 3.14 | Linguagem | Traz `uuid7` na biblioteca padrão, usado nas chaves primárias |
| FastAPI | Framework HTTP | Suporte nativo a `async`, validação com Pydantic e documentação OpenAPI automática |
| Pydantic / pydantic-settings | Validação e configuração | Valida os dados na borda da aplicação e carrega a configuração do `.env` com tipagem |
| SQLAlchemy 2 | ORM | Mapeamento declarativo tipado (`Mapped`) e suporte assíncrono |
| PostgreSQL | Banco de dados | Dados relacionais, tipo `UUID` nativo e integridade referencial |
| Alembic | Migrações | Versiona a evolução do esquema do banco junto com o código |
| Docker Compose | Ambiente | Sobe o banco com um comando, igual em qualquer máquina |
| uv | Dependências e ambiente | Rápido, com lockfile e separação entre dependências de aplicação e de desenvolvimento |
| Ruff | Lint e formatação | Uma ferramenta no lugar de várias (pylint, isort, black) e análise estática, sem precisar importar o projeto |
| Pytest | Testes | Padrão da comunidade, integrado ao `TestClient` do FastAPI |

---

## 🧱 Arquitetura

O código é organizado **por domínio**: cada entidade reúne o seu model, schema e router, e o que é comum a todas fica em `shared/`.

```mermaid
flowchart LR
    Client[Cliente] -->|HTTP| Router[Router - FastAPI]
    Router -->|valida com| Schemas[Schemas - Pydantic]
    Router --> Models[Models - SQLAlchemy]
    Models --> DB[(PostgreSQL)]
```

```
src/
├── main.py              # Cria o app FastAPI e registra os routers
├── domains/
│   └── athletes/
│       ├── models.py    # Tabela de atletas (SQLAlchemy)
│       ├── schemas.py   # Contratos de entrada e saída (Pydantic)
│       └── router.py    # Rotas HTTP do domínio
└── shared/
    ├── config.py        # Configuração via variáveis de ambiente
    └── db.py            # Base declarativa com chave primária UUID v7
tests/                   # Testes automatizados
run.py                   # Ponto de entrada para desenvolvimento local
```

---

## ⚙️ Como rodar localmente

### Pré-requisitos

- [Python 3.14+](https://www.python.org/)
- [uv](https://docs.astral.sh/uv/)
- [Docker](https://www.docker.com/) e Docker Compose
- [Git](https://git-scm.com/)

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/peterhfss/workout-fastapi.git
cd workout-fastapi

# 2. Configure as variáveis de ambiente
cp .env.example .env

# 3. Suba o banco de dados
docker compose up -d

# 4. Instale as dependências (cria o .venv a partir do uv.lock)
uv sync

# 5. Inicie o servidor
uv run python run.py
```

A aplicação fica disponível em `http://localhost:3001`.
A documentação interativa fica em `http://localhost:3001/docs`.

### Variáveis de ambiente

| Variável | Usada por | Descrição | Exemplo |
|---|---|---|---|
| `POSTGRES_USER` | Docker Compose | Usuário criado no container do PostgreSQL | `workout` |
| `POSTGRES_PASSWORD` | Docker Compose | Senha desse usuário | `workout` |
| `POSTGRES_DB` | Docker Compose | Nome do banco criado na inicialização do container | `workout_fastapi` |
| `DB_PORT` | Docker Compose | Porta da sua máquina mapeada para o PostgreSQL | `5432` |
| `DATABASE_URL` | Aplicação | String de conexão do SQLAlchemy (driver `asyncpg`), montada a partir das variáveis acima | `postgresql+asyncpg://workout:workout@localhost:5432/workout_fastapi` |

> O `.env.example` já traz valores de **desenvolvimento** que funcionam com o banco local do Docker Compose: basta copiá-lo para `.env`. O `DATABASE_URL` reaproveita as outras variáveis por interpolação, então precisa ficar **depois** delas no arquivo. Nunca versione o `.env` nem use essas credenciais em produção.

---

## 📡 Endpoints da API

| Método | Rota | Descrição | Status |
|---|---|---|:---:|
| `POST` | `/athletes` | Cadastra um atleta | 🚧 |

---

## 🧪 Testes e qualidade de código

```bash
# Testes com cobertura
uv run pytest --cov=src

# Lint (estilo, bugs comuns, imports, segurança e regras de FastAPI)
uv run ruff check .

# Formatação
uv run ruff format .
```

> A suíte de testes está em construção e acompanha a implementação das rotas.

---

## 🧠 Decisões técnicas e aprendizados

- **Organização por domínio em vez de por camada:** cada entidade concentra seu model, schema e router. Adicionar uma nova entidade não exige espalhar alterações por várias pastas.
- **Chave primária UUID v7 definida na `Base`:** todas as tabelas herdam o mesmo padrão de identificação. O UUID v7 é ordenado no tempo, o que favorece os índices do banco em comparação ao UUID v4.
- **`created_at` gerado pelo banco (`server_default`):** a data de criação fica correta mesmo quando um registro é inserido fora da API.
- **uv no lugar de `pip freeze`:** as dependências diretas são declaradas com intenção no `pyproject.toml`, separadas entre aplicação e desenvolvimento, e as versões exatas ficam travadas no `uv.lock`.
- **Ruff no lugar do pylint:** como faz análise estática, o Ruff roda sem importar o projeto, o que simplifica a integração com pre-commit. Ativar as regras de segurança (`S`) apontou o servidor exposto em `0.0.0.0`, corrigido para aceitar só conexões locais em desenvolvimento.

---

## 🚀 Próximos passos

- [ ] Sessão assíncrona com o banco e migrações com Alembic
- [ ] CRUD completo de atletas, categorias e centros de treinamento
- [ ] Hooks de pre-commit (Ruff e verificação do `uv.lock`)
- [ ] Testes automatizados das rotas
- [ ] Dockerfile da aplicação, com host e porta configuráveis por ambiente
- [ ] Pipeline de CI com GitHub Actions

---
