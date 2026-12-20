from cryptography.fernet import Fernet


def main():
    print("=== Simulacao de Ransomware ===")

    mensagem = "Informacao ficticia para teste educacional."

    # Geracao da chave
    chave = Fernet.generate_key()
    criptografia = Fernet(chave)

    # Criptografia da mensagem
    mensagem_criptografada = criptografia.encrypt(
        mensagem.encode()
    )

    print("\nMensagem original:")
    print(mensagem)

    print("\nMensagem criptografada:")
    print(mensagem_criptografada.decode())

    # Mensagem de resgate ficticia
    print("\n=== AVISO SIMULADO ===")
    print("Seus dados ficticios foram criptografados.")
    print("Nenhum pagamento e necessario.")
    print("Nenhum arquivo real foi alterado.")

    # Recuperacao da mensagem
    mensagem_recuperada = criptografia.decrypt(
        mensagem_criptografada
    ).decode()

    print("\nMensagem recuperada:")
    print(mensagem_recuperada)

    print("\nSimulacao finalizada.")


if __name__ == "__main__":
    main()