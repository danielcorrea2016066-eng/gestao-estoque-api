# Projeto: Gestão de Estoque API

Este arquivo registra o desenvolvimento do projeto, incluindo funcionalidades implementadas, conceitos estudados, decisões técnicas, problemas encontrados e próximos passos.

## 1. Objetivo do projeto

Desenvolver uma API de gerenciamento de estoque e vendas utilizando Python, FastAPI, SQL e banco de dados.

O sistema deverá ajudar pequenos comércios a controlar seus produtos, acompanhar entradas e saídas de mercadorias e registrar vendas.

O objetivo é construir uma aplicação funcional, com potencial para futuramente evoluir para um SaaS.

## 2. Tecnologias utilizadas

- **Python:** linguagem principal do projeto.
- **FastAPI:** criação das rotas e endpoints da API.
- **Uvicorn:** execução do servidor.
- **SQLAlchemy:** comunicação entre Python e banco de dados.
- **SQLite:** armazenamento dos dados.
- **Pydantic:** validação e organização dos dados recebidos e enviados pela API.
- **python-dotenv:** leitura de variáveis de ambiente.
- **Git e GitHub:** controle de versão e documentação.
- **VS Code:** ambiente de desenvolvimento.

## 3. Estrutura atual do projeto

```text
PROJETO ESTOQUE+VENDAS/
│
├── app/
│   └── main.py
│
├── database/
│   └── connection.py
│
├── models/
│   └── produto.py
│
├── routes/
│   └── produtos.py
│
├── schemas/
│   └── produto.py
│
├── tests/
│
├── venv/
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
├── LICENSE
└── NOTAS.md
```

Observação: o banco SQLite é gerado como `estoque.db` na raiz do projeto.

## 4. Funcionalidades implementadas

### Banco de dados

- SQLAlchemy instalado e configurado.
- Conexão com SQLite implementada em `database/connection.py`.
- Função `get_db()` criada para fornecer sessões do banco.
- Conexão testada com sucesso.
- Tabela `produtos` criada e visualizada no VS Code.

### Model de produto

Arquivo: `models/produto.py`

Campos implementados:

- `id`: identificador único.
- `nome`: nome do produto.
- `descricao`: descrição opcional.
- `preco`: preço do produto.
- `quantidade`: quantidade disponível em estoque.

### Schemas

Arquivo: `schemas/produto.py`

- `ProdutoCreate`: define os dados necessários para cadastrar um produto.
- `ProdutoResponse`: define os dados devolvidos pela API, incluindo o ID.

Utilizado `from_attributes = True` para permitir a conversão de objetos SQLAlchemy em respostas Pydantic.

### Rotas

Arquivo: `routes/produtos.py`

**POST /produtos/**

- Recebe os dados de um produto.
- Cria o registro no banco.
- Retorna os dados cadastrados.
- Testado com sucesso, retornando HTTP 201.

**GET /produtos/**

- Consulta todos os produtos cadastrados.
- Retorna uma lista de produtos.
- Testado com sucesso no Swagger.

### Aplicação principal

Arquivo: `app/main.py`

- Aplicação FastAPI configurada.
- Router de produtos registrado.
- Rota inicial `/` implementada.

Documentação interativa disponível em:

`http://127.0.0.1:8000/docs`

Comando para iniciar o servidor na raiz do projeto:

```powershell
uvicorn app.main:app --reload
```

## 5. Produto utilizado nos testes

Produto cadastrado pelo Swagger:

```json
{
  "id": 1,
  "nome": "Cimento CP II 50kg",
  "descricao": "Cimento para construção civil",
  "preco": 34.90,
  "quantidade": 50
}
```

Cadastro realizado com sucesso e registro armazenado no SQLite.

## 6. Conceitos importantes estudados

**API:** permite que diferentes aplicações se comuniquem por meio de requisições e respostas.

**Model:** representa a estrutura das tabelas do banco de dados.

**Schema:** define a estrutura e validação dos dados recebidos e enviados pela API.

**CRUD:**

- Create: criar registros.
- Read: consultar registros.
- Update: atualizar registros.
- Delete: excluir registros.

**Session:** representa uma sessão de comunicação com o banco de dados.

**Dependency Injection:** mecanismo utilizado pelo FastAPI para fornecer dependências, como a sessão do banco.

**Commit:** confirma e salva as alterações realizadas no banco de dados.

**Refresh:** atualiza o objeto com os dados persistidos, como o ID gerado automaticamente.

**HTTP 201:** indica que um recurso foi criado com sucesso.

**HTTP 404:** indica que o recurso solicitado não foi encontrado.

## 7. Problemas encontrados e soluções

| Problema | Solução |
|---|---|
| Dificuldade no primeiro push | Configuração e sincronização do Git |
| Configuração do ambiente | Criação de ambiente virtual |
| Proteção de informações sensíveis | Utilização de `.env` e `.gitignore` |
| Erro ao iniciar o Uvicorn | Identificação de que `main.py` está dentro de `app`; comando corrigido para `uvicorn app.main:app --reload` |
| Erro de definição de classe no Schema | Correção da declaração e herança entre `ProdutoCreate` e `ProdutoResponse` |

## 8. Decisões do projeto

- Desenvolver o projeto por etapas.
- Priorizar funcionalidades realmente úteis.
- Manter o código organizado e documentado.
- Utilizar boas práticas de programação.
- Evitar implementar funcionalidades sem compreender seu funcionamento.
- Testar cada funcionalidade pelo Swagger antes de avançar.
- Registrar alterações importantes utilizando commits no Git.

## 9. Próximas etapas

1. Implementar consulta individual de produto por ID.
2. Tratar produtos inexistentes com HTTP 404.
3. Implementar atualização de produtos (PUT).
4. Implementar exclusão de produtos (DELETE).
5. Criar controle de movimentação de estoque.
6. Implementar entradas e saídas de mercadorias.
7. Implementar registro de vendas.
8. Desenvolver testes automatizados.
9. Avaliar melhorias na estrutura e segurança da API.

## 10. Diário de desenvolvimento

### 20/12/2026

**Avanços realizados:**

- Configuração e teste da conexão SQLite.
- Criação do Model Produto.
- Criação dos Schemas ProdutoCreate e ProdutoResponse.
- Criação da tabela produtos.
- Implementação da função get_db().
- Implementação da rota POST /produtos/.
- Primeiro cadastro de produto realizado com sucesso.
- Implementação da rota GET /produtos/.
- Consulta de produtos testada com sucesso.
- Correção do comando de inicialização do servidor.

**Estado atual:**

A API já consegue cadastrar produtos e listar os produtos armazenados no banco de dados.

**Ponto exato de retomada:**

Implementar `GET /produtos/{produto_id}` no arquivo `routes/produtos.py`.

Testar:
- Consulta do produto com ID 1.
- Consulta de um ID inexistente, esperando HTTP 404.

Depois, continuar com atualização e exclusão de produtos.

**Objetivo de aprendizagem:** compreender cada parte do código e desenvolver autonomia para construir, testar e manter a aplicação.

---

Este documento deve ser atualizado ao final de cada sessão de desenvolvimento.