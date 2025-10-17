nome = input("Digite o nome do(a) aluno(a): ")
qtd = int(input('Quantas notas serão inseridas? '))
notas = []
# lê as notas e adiciona na lista
for i in range(qtd):   
    nota = float(input(f'Digite a nota {i+1}: '))  # use float para permitir decimal
    notas.append(nota)

# função para calcular média
def calcular_media(notas):
    soma = 0
    for nota in notas:        # percorre cada valor diretamente
        soma += nota
    media = soma / len(notas) # divide pelo total de notas
    return media
    
# função para mostrar resultado
def apresentar_resultado(nome, media):
    if media >= 7:
        print(f'O(a) aluno(a) {nome} foi aprovado com média {media:.2f}')
    else:
        print(f'O(a) aluno(a) {nome} foi reprovado com média {media:.2f}')

# chama a função calcular_media e guarda o resultado
media = calcular_media(notas)

# chama a função apresentar_resultado para mostrar o resultado
apresentar_resultado(nome, media)






