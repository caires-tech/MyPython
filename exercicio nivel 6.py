# define a função que recebe nome e idade
def apresentar_pessoa(nome, idade):
    return f"O(a) {nome} tem {idade} anos."

# programa principal
nome = input("Digite o nome: ")
idade = int(input("Digite a idade: "))

# chama a função e guarda o retorno
mensagem = apresentar_pessoa(nome, idade)

# mostra a mensagem na tela
print(mensagem)