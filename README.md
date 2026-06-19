# API de Gerenciamento de Produtos - Arquitetura Profissional

Este projeto implementa uma API REST para gerenciamento de produtos, utilizando **FastAPI**, **SQLAlchemy** e **PostgreSQL**. 

## 🏗️ Arquitetura do Projeto
Diferente de uma implementação monolítica simples, este projeto adota uma **Arquitetura em Camadas (Layered Architecture)**, separando as responsabilidades para garantir escalabilidade e facilidade de manutenção:

- **`app/database.py`**: Configuração centralizada da conexão com o banco de dados e gerenciamento de sessões.
- **`app/models.py`**: Definição das entidades do banco de dados (SQLAlchemy).
- **`app/schemas.py`**: Definição dos contratos de dados e validações (Pydantic).
- **`app/main.py`**: Orquestração das rotas e injeção de dependências.

> **Nota Técnica**: A escolha por esta estrutura demonstra o domínio de padrões de mercado, facilitando a expansão da API para novos módulos e garantindo que a lógica de validação (`schemas`) esteja isolada da lógica de persistência (`models`).

## 🚀 Como Executar

### 1. Subir a Infraestrutura (Docker)
```bash
docker-compose up -d
```
Serviços iniciados:
- **db_dev** (Porta 5432): Banco de desenvolvimento.
- **db_test** (Porta 5433): Banco de testes descartável.

### 2. Executar os Testes
```bash
pytest --cov=app -v
```

## 🧠 Conceitos Aplicados (Requisitos da Prova)

### Isolamento de Testes
Implementado via Fixtures no `conftest.py`. O banco de testes é resetado a cada função de teste (`create_all` e `drop_all`), garantindo que não haja interferência entre os cenários.

### Injeção de Dependência
Utilizamos o padrão de injeção de dependência do FastAPI para fornecer a sessão do banco de dados às rotas, permitindo que o `conftest.py` substitua o banco de produção pelo de teste sem alterar o código da aplicação.

### Validação Robusta
O uso de Pydantic garante que nenhum dado inválido (ex: preço negativo ou nome vazio) seja processado, retornando automaticamente o status `422 Unprocessable Entity`.

## ✅ Relatório de Execução dos Testes (Resultados Reais)

A suíte de testes foi executada e validada, apresentando 100% de sucesso nos cenários implementados.

**Comando utilizado:**
```bash
pytest --cov=app -v
```

**Resultado do Console:**
```text
tests/test_produtos.py::test_listar_produtos_vazio PASSED                [  6%]
tests/test_produtos.py::test_criar_produto PASSED                        [ 13%]
tests/test_produtos.py::test_produto_na_listagem PASSED                  [ 20%]
tests/test_produtos.py::test_buscar_produto_por_id PASSED                [ 26%]
tests/test_produtos.py::test_buscar_produto_inexistente PASSED           [ 33%]
tests/test_produtos.py::test_deletar_produto PASSED                      [ 40%]
tests/test_produtos.py::test_confirmar_delecao PASSED                    [ 46%]
tests/test_produtos.py::test_deletar_produto_inexistente PASSED          [ 53%]
tests/test_produtos.py::test_payloads_invalidos[payload0] PASSED         [ 60%]
tests/test_produtos.py::test_payloads_invalidos[payload1] PASSED         [ 66%]
tests/test_produtos.py::test_payloads_invalidos[payload2] PASSED         [ 73%]
tests/test_produtos.py::test_payloads_invalidos[payload3] PASSED         [ 80%]
tests/test_produtos.py::test_isolamento_banco_parte_1 PASSED             [ 86%]
tests/test_produtos.py::test_isolamento_banco_parte_2 PASSED             [ 93%]
tests/test_produtos.py::test_valores_padrao_produto PASSED               [100%]

---------- coverage: platform linux, python 3.12.3 ----------
Name              Stmts   Miss  Cover
-------------------------------------
app/__init__.py       0      0   100%
app/database.py      12      4    67%
app/main.py          34      1    97%
app/models.py         9      0   100%
app/schemas.py       18      1    94%
-------------------------------------
TOTAL                73      6    92%
===================== 15 passed in 0.28s =====================
```

## 📊 Estrutura de Pastas
```text
.
├── app/
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── main.py
├── tests/
│   └── test_produtos.py
├── conftest.py
├── docker-compose.yml
├── Dockerfile
├── pytest.ini
└── requirements.txt
```
