from cryptography.fernet import Fernet, InvalidToken
import os


def carregar_chave():
    with open("chave.key", "rb") as chave_file:
        return chave_file.read()


def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()

    try:
        dados_descriptografados = f.decrypt(dados)
    except InvalidToken:
        print(
            f"Erro: Não foi possível descriptografar o arquivo {arquivo}. "
            "A chave pode estar incorreta ou o arquivo pode estar corrompido."
        )
        return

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
    if not os.path.exists("chave.key"):
        print("Chave não encontrada. Execute ransomware.py primeiro.")
        return
    chave = carregar_chave()
    arquivos = encontrar_arquivos("teste_files")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    print("Arquivos restaurados com sucesso!")


if __name__ == "__main__":
    main()
