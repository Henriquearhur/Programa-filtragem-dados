Dados_coletados = [
    {"nome": "Josiane", "altura": 1.99, "sexo": "F"},
    {"nome": "Carlos", "altura": 1.53, "sexo": "M"},
    {"nome": "Pedro", "altura": 1.79, "sexo": "M"},
    {"nome": "Carla", "altura": 1.65, "sexo": "F"},
    {"nome": "Patricia", "altura": 1.61, "sexo": "F"},
    {"nome": "Marcos", "altura": 1.68, "sexo": "M"},
    {"nome": "Felipe", "altura": 2.01, "sexo": "M"},
    {"nome": "José", "altura": 1.75, "sexo": "M"},
    {"nome": "Carolina", "altura": 1.95, "sexo": "F"},
    {"nome": "Julia", "altura": 1.59, "sexo": "F"},
    {"nome": "Ignacio", "altura": 2.01, "sexo": "M"},
    {"nome": "Raquel", "altura": 1.89, "sexo": "F"},
    {"nome": "Ravel", "altura": 1.95, "sexo": "F"},
    {"nome": "Pietra", "altura": 1.85, "sexo": "F"},
    {"nome": "Marcelina", "altura": 1.61, "sexo": "F"},
    {"nome": "Marcela", "altura": 1.67, "sexo": "F"}

]

maior_altura = Dados_coletados[0]['altura']
nome_maior = Dados_coletados[0]['nome']

menor_altura = Dados_coletados[0]['altura']
nome_menor = Dados_coletados[0]['nome']

soma_alturas_homens = 0.0
quantidade_homens = 0

quantidade_mulheres = 0



for pessoa in Dados_coletados:
    if pessoa['altura'] > maior_altura:
        maior_altura = pessoa['altura']
        nome_maior = pessoa['nome']

    if pessoa['altura'] < menor_altura:
        menor_altura = pessoa['altura']
        nome_menor = pessoa['nome']

    if pessoa['sexo'] == "M" :
            soma_alturas_homens += pessoa['altura']
            quantidade_homens += 1

    if quantidade_homens > 0:
         media_altura_homens = soma_alturas_homens / quantidade_homens
    else:
         media_altura_homens = 0

    if pessoa['sexo'] == "F":
        quantidade_mulheres += 1



print(f"Maior altura da lista e de {nome_maior}, {maior_altura} e a menor altura da lista e {nome_menor}, {menor_altura}")
print(f"A média de altura das pessoas do gênero Masculino é: {media_altura_homens:.2f}m")
print(f"A quantidade de mulheres na lista é: {quantidade_mulheres}")



