nome = input("Digite seu nome: ")
idade = int(input("Digite a sua idade: "))

print(nome)

if idade > 20:
    print("Você pode entrar nas festa!")
else:
    print("Você não pode entrar nas festa!")

with open("base dados.csv", "a") as arquivo: 
    arquivo.write(f'seja bem vindo {nome}.\n')