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
- `ProdutoUpdate`: define os dados que podem ser enviados durante uma atualização. Todos os campos são opcionais, permitindo atualizações parciais.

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

**GET /produtos/{produto_id}**

- Consulta um produto específico pelo ID.
- Retorna os dados do produto encontrado.
- Retorna HTTP 404 quando o produto não existe.
- Testado com sucesso no Swagger.

**PUT /produtos/{produto_id}**

- Recebe o ID do produto e os dados para atualização.
- Verifica se o produto existe.
- Permite atualizar todos os campos ou somente os campos enviados.
- Utiliza `model_dump(exclude_unset=True)` para ignorar campos não enviados.
- Utiliza `setattr()` para atualizar dinamicamente os atributos do produto.
- Salva as alterações com `commit()`.
- Atualiza o objeto com `refresh()`.
- Retorna o produto atualizado.
- Testado com sucesso no Swagger, incluindo atualização completa, parcial e produto inexistente.

Observação: a rota PUT atualmente permite atualização parcial. Futuramente, podemos estudar a convenção HTTP do PATCH para esse comportamento.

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

Durante os testes de atualização, o preço foi alterado para R$ 38,90 e posteriormente para R$ 42,50.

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

**model_dump():** transforma um objeto Pydantic em um dicionário.

**exclude_unset=True:** faz com que campos não enviados na requisição sejam excluídos do dicionário gerado.

**items():** permite percorrer os pares de chave e valor de um dicionário.

**setattr():** permite alterar dinamicamente um atributo de um objeto.

**HTTP 201:** indica que um recurso foi criado com sucesso.

**HTTP 404:** indica que o recurso solicitado não foi encontrado.

**PUT:** método HTTP utilizado para atualizar um recurso.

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

1. Implementar exclusão de produtos (DELETE).
2. Testar exclusão de produto existente e inexistente.
3. Revisar e completar o CRUD de produtos.
4. Criar controle de movimentação de estoque.
5. Implementar entradas e saídas de mercadorias.
6. Implementar registro de vendas.
7. Desenvolver testes automatizados.
8. Avaliar melhorias na estrutura e segurança da API.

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

### 25/12/2026

**Avanços realizados:**

- Implementação e teste da rota GET /produtos/{produto_id}.
- Tratamento de produto inexistente com HTTP 404.
- Criação do Schema ProdutoUpdate.
- Implementação da rota PUT /produtos/{produto_id}.
- Implementação de atualização completa e parcial.
- Utilização de `model_dump(exclude_unset=True)`.
- Utilização de `setattr()` para atualização dinâmica dos atributos.
- Testes de atualização realizados com sucesso no Swagger.
- Teste de produto inexistente com retorno HTTP 404.

**Estado atual:**

A API já consegue cadastrar, listar, consultar individualmente e atualizar produtos armazenados no SQLite.

O CRUD está com três operações principais implementadas (Create, Read e Update). Falta implementar a exclusão (Delete).

**Ponto exato de retomada:**

Implementar `DELETE /produtos/{produto_id}` no arquivo `routes/produtos.py`.

Testar:
- Exclusão de um produto existente.
- Tentativa de exclusão de um ID inexistente.
- Verificar se o produto realmente foi removido do banco.

**Objetivo de aprendizagem:** compreender cada parte do código e desenvolver autonomia para construir, testar e manter a aplicação.

---

Este documento deve ser atualizado ao final de cada sessão de desenvolvimento.