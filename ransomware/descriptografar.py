from cryptography.fernet import Fernet
from cryptography.fernet import InvalidToken
import os


def carregar_chave():
    pasta_script = os.path.dirname(os.path.abspath(__file__))
    caminho_chave = os.path.join(pasta_script, "chave.key")
    with open(caminho_chave, "rb") as chave_file:
        return chave_file.read()


def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados_criptografados = file.read()
    dados_descriptografados = f.decrypt(dados_criptografados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)


def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if not nome.endswith(".key"):
                lista.append(caminho)
    return lista


def main():
    pasta_script = os.path.dirname(os.path.abspath(__file__))
    chave = carregar_chave()
    arquivos = encontrar_arquivos(os.path.join(pasta_script, "test_files"))
    arquivos_descriptografados = 0

    for arquivo in arquivos:
        try:
            descriptografar_arquivo(arquivo, chave)
            arquivos_descriptografados += 1
            print("Descriptografado:", arquivo)
        except InvalidToken:
            print("Arquivo ignorado (dados invalidos ou chave incorreta):", arquivo)
        except (OSError, ValueError) as erro:
            print("Erro ao descriptografar", arquivo, "-", erro)

    print(
        f"Processamento concluido: {arquivos_descriptografados} "
        f"arquivo(s) descriptografado(s)."
    )

if __name__ == "__main__":
    main()