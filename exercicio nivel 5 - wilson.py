#exercício que pede quantos cadastros vai fazer, então digita os nomes e idade e encontra o mais velho e o mais novo

#minha versão 
qtd = int(input('Quantas pessoas quer cadastrar? '))
cadastro = []
for i in range(qtd):   
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    cadastro.append([nome, idade])
idade_velho = (cadastro[0][1])
idade_novo = (cadastro[0][1])
for i in range(qtd):
    if cadastro[i][1] > idade_velho:
        idade_velho = cadastro[i][1]
        nome_velho = cadastro[i][0]   
    if cadastro[i][1] < idade_novo:
        idade_novo = cadastro[i][1]
        nome_novo = cadastro[i][0]     
print(f'O(a) {nome_velho} tem {idade_velho} anos e é o(a) mais velho(a) do cadastro.')
print(f'O(a) {nome_novo} tem {idade_novo} anos e é o(a) mais novo(a) do cadastro.')

#versão aprimorada
qtd = int(input('Quantas pessoas quer cadastrar? '))
cadastro = []
for _ in range(qtd):   # _ é usado quando não precisamos do índice
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    cadastro.append([nome, idade])
# inicializa com a primeira pessoa
nome_velho, idade_velho = cadastro[0]
nome_novo, idade_novo = cadastro[0]
for pessoa in cadastro:  # percorre diretamente cada sublista
    nome, idade = pessoa
    if idade > idade_velho:
        nome_velho, idade_velho = nome, idade
    if idade < idade_novo:
        nome_novo, idade_novo = nome, idade
print(f'O(a) {nome_velho} tem {idade_velho} anos e é o(a) mais velho(a) do cadastro.')
print(f'O(a) {nome_novo} tem {idade_novo} anos e é o(a) mais novo(a) do cadastro.')

#versão super enxuta

qtd = int(input('Quantas pessoas quer cadastrar? '))
cadastro = []
for _ in range(qtd):
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    cadastro.append([nome, idade])
# encontra a pessoa mais velha
nome_velho, idade_velho = max(cadastro, key=lambda pessoa: pessoa[1])
# encontra a pessoa mais nova
nome_novo, idade_novo = min(cadastro, key=lambda pessoa: pessoa[1])
print(f'O(a) {nome_velho} tem {idade_velho} anos e é o(a) mais velho(a) do cadastro.')
print(f'O(a) {nome_novo} tem {idade_novo} anos e é o(a) mais novo(a) do cadastro.')       
    
    

