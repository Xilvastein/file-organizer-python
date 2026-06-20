import os
import shutil

# Caminho da pasta Arquivos
PASTA = os.path.join(
    os.path.dirname(__file__),
    "Arquivos"
)

# Categorias de arquivos
TIPOS = {
    ".pdf": "PDFs",
    ".jpg": "Imagens",
    ".jpeg": "Imagens",
    ".png": "Imagens",
    ".docx": "Documentos",
    ".txt": "Textos"
}

print("Pasta encontrada:", PASTA)
print("Existe?", os.path.exists(PASTA))

if not os.path.exists(PASTA):
    print("A pasta 'Arquivos' não foi encontrada.")
    exit()

contador = 0

for arquivo in os.listdir(PASTA):

    caminho_arquivo = os.path.join(PASTA, arquivo)

    # Ignora pastas e processa apenas arquivos
    if os.path.isfile(caminho_arquivo):

        extensao = os.path.splitext(arquivo)[1].lower()

        if extensao in TIPOS:

            pasta_destino = os.path.join(
                PASTA,
                TIPOS[extensao]
            )

            os.makedirs(
                pasta_destino,
                exist_ok=True
            )

            shutil.move(
                caminho_arquivo,
                os.path.join(
                    pasta_destino,
                    arquivo
                )
            )

            contador += 1

            print(
                f"{arquivo} -> {TIPOS[extensao]}"
            )

print("\n========================")
print(f"{contador} arquivos organizados.")
print("========================")