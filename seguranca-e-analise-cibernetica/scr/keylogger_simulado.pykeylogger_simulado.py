from datetime import datetime


def main():
    print("=== Simulacao de Registro de Entradas ===")
    print("Utilize apenas informacoes ficticias.")
    print("A mensagem sera armazenada localmente.")

    mensagem = input("\nDigite uma mensagem de teste: ")

    data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with open(
        "registro_simulado.txt",
        "a",
        encoding="utf-8"
    ) as arquivo:
        arquivo.write(f"[{data}] {mensagem}\n")

    print("\nMensagem registrada com sucesso.")
    print("Arquivo: registro_simulado.txt")
    print("Nenhuma informacao foi enviada externamente.")


if __name__ == "__main__":
    main()