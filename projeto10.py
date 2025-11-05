import pandas as pd 
import random



# Cria o DataFrame vazio para armazenar os usuários
usuarios = pd.DataFrame(columns=["ID", "Usuario", "Senha"])

# Função para gerar ID aleatório
def gerar_id():
    return random.randint(1000, 9999)

# Função para cadastrar novo usuário
def cadastrar_usuario():
    global usuarios
    usuario = input("Digite o nome de usuário: ").strip()

    # Verifica se já existe
    if usuario in usuarios["Usuario"].values:
        print(" Usuário já existe.")
        return

    senha = input("Digite a senha (ou deixe vazio para gerar automaticamente): ").strip()
    
    # Gera senha aleatória se o campo estiver vazio
    if senha == "":
        senha = str(random.randint(100000, 999999))
        print(f" Senha gerada automaticamente: {senha}")

    # Adiciona o novo usuário no DataFrame
    novo_usuario = pd.DataFrame({
        "ID": [gerar_id()],
        "Usuario": [usuario],
        "Senha": [senha]
    })

    usuarios = pd.concat([usuarios, novo_usuario], ignore_index=True)
    print(" Usuário cadastrado com sucesso!")

# Função para login
def login():
    usuario = input("Usuário: ").strip()
    senha = input("Senha: ").strip()

    # Verifica se o usuário e senha correspondem
    encontrado = usuarios[(usuarios["Usuario"] == usuario) & (usuarios["Senha"] == senha)]

    if not encontrado.empty:
        print(f" Login realizado com sucesso! Bem-vindo(a), {usuario}.")
    else:
        print(" Usuário ou senha incorretos.")

# Menu principal
def menu():
    while True:
        print("\n=== SISTEMA DE LOGIN E CADASTRO ===")
        print("1. Cadastrar novo usuário")
        print("2. Fazer login")
        print("3. Listar todos os usuários (admin)")
        print("4. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            login()
        elif opcao == "3":
            print("\n Usuários cadastrados:")
            print(usuarios)
        elif opcao == "4":
            print(" Saindo do sistema. Até logo!")
            break
        else:
            print(" Opção inválida. Tente novamente.")

# Executa o sistema
if __name__ == "__main__":
    menu()