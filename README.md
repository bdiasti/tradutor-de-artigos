# Tradutor de Artigos DOCX

Traduz documentos `.docx` do inglês para português usando o **Azure AI Translator**.

## Pré-requisitos

- Docker e Docker Compose instalados
- Credenciais do [Azure AI Translator](https://portal.azure.com)

## Configuração

1. Copie o arquivo de exemplo e preencha com suas credenciais:

```bash
cp .env.example .env
```

Edite o `.env`:

```env
TRANSLATOR_ENDPOINT=https://api.cognitive.microsofttranslator.com
TRANSLATOR_KEY=sua-chave-aqui
TRANSLATOR_REGION=eastus2
TARGET_LANGUAGE=pt-br
```

2. Coloque o arquivo `.docx` na pasta `input/`:

```bash
cp seu-artigo.docx input/document.docx
```

## Como rodar

```bash
docker-compose up --build
```

O arquivo traduzido será salvo em `output/document_translated.docx`.

## Estrutura do projeto

```
tradutor-de-artigos/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── translator.py        # lógica principal
├── test_translator.py   # testes unitários
├── .env.example
├── input/               # coloque o .docx aqui
└── output/              # tradução gerada aqui
```

## Rodar os testes

```bash
pip install requests python-docx
python -m pytest test_translator.py -v
```

Ou dentro do Docker:

```bash
docker-compose run --rm translator python -m pytest test_translator.py -v
```
