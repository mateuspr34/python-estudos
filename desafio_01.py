nome = input("Qual é o seu nome? ")
idade = int(input("Qual é a sua idade? "))
cidade = input("Qual cidade você mora? ")

print("\n--- DADOS CADASTRADOS ---")
print("Nome:", nome)
print("Idade:", idade)
print("Cidade:", cidade)

if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")
