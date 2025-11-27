
import os
import re
import shutil
from datetime import datetime

# Instale a biblioteca PyMuPDF com: pip install PyMuPDF
try:
    import fitz  # PyMuPDF
except ImportError:
    print("Erro: A biblioteca PyMuPDF não está instalada.")
    print("Por favor, instale-a executando: pip install PyMuPDF")
    exit()

# --- Configuração ---
PASTA_ENTRADA = "pdfs_para_organizar"
PASTA_SAIDA = "pdfs_organizados"

# --- Funções ---

def extrair_texto_do_pdf(caminho_pdf):
    """Extrai o texto de um arquivo PDF."""
    try:
        with fitz.open(caminho_pdf) as doc:
            texto = ""
            for pagina in doc:
                texto += pagina.get_text()
            return texto
    except Exception as e:
        print(f"Erro ao ler o arquivo PDF {caminho_pdf}: {e}")
        return ""

def identificar_cliente(texto_pdf):
    """Identifica o nome do cliente no texto extraído do PDF."""
    # Tenta encontrar o nome do cliente usando padrões comuns (ex: "Cliente: NOME")
    padroes = [
        r"Cliente:\s*(.+)",
        r"Empresa:\s*(.+)",
        r"Razão Social:\s*(.+)"
    ]
    for padrao in padroes:
        correspondencia = re.search(padrao, texto_pdf, re.IGNORECASE)
        if correspondencia:
            # Limpa e retorna o nome do cliente
            return re.sub(r'[^a-zA-Z0-9\s]', '', correspondencia.group(1)).strip()
    return None

def organizar_pdfs():
    """Organiza os arquivos PDF da pasta de entrada para a de saída."""
    print(f"Iniciando a organização de PDFs da pasta '{PASTA_ENTRADA}'...")

    # Cria as pastas de entrada e saída se não existirem
    os.makedirs(PASTA_ENTRADA, exist_ok=True)
    os.makedirs(PASTA_SAIDA, exist_ok=True)

    # Lista todos os arquivos na pasta de entrada
    arquivos_na_pasta = os.listdir(PASTA_ENTRADA)
    arquivos_pdf = [f for f in arquivos_na_pasta if f.lower().endswith(".pdf")]

    if not arquivos_pdf:
        print("Nenhum arquivo PDF encontrado na pasta de entrada.")
        return

    for nome_arquivo in arquivos_pdf:
        caminho_arquivo_original = os.path.join(PASTA_ENTRADA, nome_arquivo)
        texto_pdf = extrair_texto_do_pdf(caminho_arquivo_original)

        if not texto_pdf:
            continue

        # Identifica o cliente
        nome_cliente = identificar_cliente(texto_pdf)
        if not nome_cliente:
            print(f"Não foi possível identificar o cliente para o arquivo: {nome_arquivo}")
            continue

        # Cria a pasta do cliente
        pasta_cliente = os.path.join(PASTA_SAIDA, nome_cliente)
        os.makedirs(pasta_cliente, exist_ok=True)

        # Cria a pasta da data (Ano-Mês)
        data_hoje = datetime.now()
        pasta_data = os.path.join(pasta_cliente, data_hoje.strftime("%Y-%m"))
        os.makedirs(pasta_data, exist_ok=True)

        # Move o arquivo
        novo_caminho_arquivo = os.path.join(pasta_data, nome_arquivo)
        shutil.move(caminho_arquivo_original, novo_caminho_arquivo)
        print(f"Arquivo '{nome_arquivo}' movido para '{novo_caminho_arquivo}'")

    print("\nOrganização concluída!")

# --- Execução ---

if __name__ == "__main__":
    organizar_pdfs()


#crie um script que le excel e cria dashboards  
