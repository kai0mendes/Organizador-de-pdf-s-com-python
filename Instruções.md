# Tutorial: Como Usar o Script para Organizar PDFs Contábeis

Este guia explica como usar o script `organize_pdfs.py` para organizar automaticamente seus arquivos PDF.

## Passo 1: Ativar o Ambiente Virtual

Antes de executar qualquer comando, você precisa ativar o ambiente virtual do Python. Abra o terminal e execute:

```bash
source .venv/bin/activate
```

## Passo 2: Instalar a Biblioteca Necessária

O script precisa de uma biblioteca chamada `PyMuPDF` para ler o conteúdo dos arquivos PDF. Instale-a com o seguinte comando:

```bash
pip install PyMuPDF
```

Adicione também essa dependência ao seu arquivo `requirements.txt` para garantir que ela seja instalada no futuro. Abra o arquivo `requirements.txt` e adicione a seguinte linha no final:

```
PyMuPDF
```

Depois, você pode rodar `pip install -r requirements.txt` para instalar todas as dependências do projeto.

## Passo 3: Criar a Pasta de Entrada

O script procura os PDFs em uma pasta específica. Crie uma pasta chamada `pdfs_para_organizar` no mesmo diretório onde o script está.

```bash
mkdir pdfs_para_organizar
```

## Passo 4: Adicionar os PDFs

Mova ou copie todos os arquivos PDF que você deseja organizar para dentro da pasta `pdfs_para_organizar`.

## Passo 5: Executar o Script

Com tudo preparado, execute o script a partir do seu terminal:

```bash
python organize_pdfs.py
```

O script começará a processar os arquivos. Ele vai:
1.  Ler cada PDF.
2.  Tentar identificar o nome do cliente dentro do conteúdo do PDF.
3.  Criar uma pasta com o nome do cliente em `pdfs_organizados`.
4.  Criar uma subpasta com o ano e o mês atuais (ex: `2023-10`).
5.  Mover o PDF para a pasta correta.

## Passo 6: Verificar os Resultados

Após a execução, você encontrará todos os seus PDFs organizados na pasta `pdfs_organizados`, separados por cliente e por data.

---

### Solução de Problemas

- **Cliente não identificado:** Se o script não conseguir identificar o cliente em um PDF, ele informará no terminal. Isso pode acontecer se o nome do cliente não estiver claramente indicado no texto do documento. O script procura por termos como "Cliente:", "Empresa:" ou "Razão Social:".
- **Erro de biblioteca:** Se você receber uma mensagem sobre a falta da biblioteca `PyMuPDF` ou `fitz`, certifique-se de que ativou o ambiente virtual (Passo 1) e instalou a dependência corretamente (Passo 2).
