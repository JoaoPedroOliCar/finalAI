# Multi-Agent RAG Assistant

## Integrante

* João Pedro de Oliveira de Carvalho

---

# Descrição do Projeto

Este projeto consiste na implementação de um sistema **Multi-Agent RAG (Retrieval-Augmented Generation)** capaz de responder perguntas sobre documentos PDF utilizando um Modelo de Linguagem (LLM) executado localmente.

O sistema realiza a leitura de documentos, gera embeddings semânticos, armazena-os em um banco vetorial e recupera os trechos mais relevantes para que o modelo possa gerar respostas fundamentadas no conteúdo do documento.

---

# Objetivo

Desenvolver um assistente baseado em Inteligência Artificial capaz de responder perguntas utilizando uma base documental, empregando uma arquitetura multiagente e modelos executados localmente.

---

# Arquitetura Multiagente

O sistema é composto por dois agentes especializados:


## Retriever Agent

Responsável por consultar a base vetorial (ChromaDB), recuperando os trechos mais relevantes do documento para responder à pergunta do usuário.

Suas responsabilidades incluem:

* Receber a consulta;
* Realizar busca semântica utilizando embeddings;
* Retornar o contexto encontrado.

## Answer Agent

Recebe a pergunta original juntamente com o contexto recuperado e utiliza o modelo de linguagem local para gerar a resposta final.

---

# Ferramentas (Tools)

Os agentes utilizam as seguintes ferramentas:

* Carregamento de arquivos PDF;
* Divisão do documento em chunks;
* Geração de embeddings;
* Busca semântica utilizando ChromaDB.

---

# Utilização do MCP

não foi implementado
---

# Estratégia de RAG

O fluxo de funcionamento do sistema segue as seguintes etapas:

1. Carregamento do documento PDF;
2. Divisão em pequenos trechos (chunks);
3. Geração de embeddings utilizando Sentence Transformers;
4. Armazenamento dos vetores no ChromaDB;
5. Recuperação dos trechos semanticamente mais relevantes;
6. Envio do contexto recuperado ao modelo de linguagem;
7. Geração da resposta final.

---

# Base de Conhecimento

A base de conhecimento é composta por documentos PDF armazenados na pasta `docs/`.

---

# Embeddings e Armazenamento Vetorial

Modelo de embeddings utilizado:

* `sentence-transformers/all-MiniLM-L6-v2`

Banco vetorial:

* ChromaDB

---

# Modelo Local Utilizado

Modelo de linguagem:

* `llama3.2:3b`

Executado localmente através do **Ollama**.

---

# Tecnologias Utilizadas

* Python
* LangChain
* Ollama
* ChromaDB
* Sentence Transformers
* Hugging Face
* PyPDF

---

# Dependências

As principais dependências do projeto são:

* langchain
* langchain-community
* langchain-ollama
* chromadb
* sentence-transformers
* pypdf
* tqdm

---

# Instalação

Criar o ambiente virtual:

```bash
python -m venv .venv
```

Ativar o ambiente (Windows):

```cmd
.venv\Scripts\activate
```

Instalar as dependências:

```bash
pip install -r requirements.txt
```

Baixar o modelo local:

```bash
ollama pull llama3.2:3b
```

---

# Execução

Executar a aplicação:

```bash
python main.py
```

---

# Exemplo de Uso

```
Você: Resuma o documento

Assistente:
O documento apresenta os requisitos para o desenvolvimento de um sistema Multi-Agent RAG utilizando modelos locais, recuperação semântica, banco vetorial ChromaDB e arquitetura baseada em agentes.
```

---

# Estrutura do Projeto

```
multiagent-rag/
│
├── agents/
│   ├── planner.py
│   ├── retriever.py
│   └── answer.py
│
├── docs/
│
├── rag.py
├── tools.py
├── main.py
└── README.md
```

---

# Considerações Finais

O projeto demonstra a aplicação prática de uma arquitetura Multi-Agent integrada a uma estratégia de Retrieval-Augmented Generation (RAG), utilizando modelos locais, embeddings semânticos e armazenamento vetorial para responder perguntas baseadas em documentos PDF.
