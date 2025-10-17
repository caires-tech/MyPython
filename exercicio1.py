nome = input('Digite seu nome: ')
idade = int(input('Qual a sua idade? '))
futuro = int(input('Quantos anos no futuro quer saber? '))

novaidade = idade + futuro

if novaidade < 12:
    categoria = 'Criança'
elif 12 <= novaidade <= 17:
    categoria = 'Aborrescente'
elif 18 <= novaidade <= 59:
    categoria = 'Adulto'
else:
    categoria = 'Idoso'

print(f'Olá {nome}!, Daqui a {futuro} anos você terá {novaidade} anos e será {categoria}')