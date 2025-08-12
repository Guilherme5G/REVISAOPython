'''lista = [1,True, 0.2,'daisubdfsai']
for i in range(len(lista)):
    print(f"lista[{i}] = {lista[i]}")

for elem in lista:
    print(elem)'''
from idlelib.colorizer import prog_group_name_to_tag
from multiprocessing.context import set_spawning_popen

'''#faça a media dos elementos de uma lista
lista = [2,3,5,6,7,1,9,3,6,8,10,9]
#com range
soma = 0
for i in range(len(lista)):
    soma += lista[i]

media = soma/len(lista)
print(f"A media da lista é {media}")

#sem range
soma = 0
for num in lista:
    soma += num

media = soma/len(lista)
print(f"A media da lista é {media}")'''


#Verifique se o professor cidade esta na lista
'''profs = ['leandro', 'danilo', 'cidade', 'demetrius', 'lucas', 'aurelio', 'jessica']
achei = False
for professor in profs:
    if professor == 'cidade':
        achei = True
        break
if achei:
    print("Achei")
else:
    print("Nao achei")
    
    
for i in range(len(profs)):
    if profs[i] == 'cidade':
        print(f"professor encontrado no indice {i}")
        break'''


#Se tiver achado o professor cidade, mostre a materia que ele ensina
'''
profs = ['leandro', 'danilo', 'cidade', 'demetrius', 'lucas', 'aurelio', 'jessica']
materias = ['storinha', 'python', 'front', 'duina', 'webi', 'swtx', 'calculo']
achei = False
for i in range(len(profs)):
    if profs[i] == 'cidade':
        print(f"O prof {profs[i]} da a materia de {materias[i]}")
        break
'''


'''
profs = ['leandro', 'danilo', 'cidade', 'demetrius', 'lucas', 'aurelio', 'jessica']
materias = ['storinha', 'python', 'front', 'duina', 'webi', 'swtx', 'calculo']

print("Lista de professores\n",
      *profs, sep='\n')
print("====================================")
escolha = input("Escolha um professor: ")
while escolha not in profs:
    escolha = input("Escolha um professor: ")
    print(profs)

achei = False
for i in range(len(profs)):
    if profs[i] == escolha:
        print(f"Voce escolheu {profs[i]} e ele leciona a materia de {materias[i]}")
        break
'''




















#lista revisao
'''
def verifica_numero(msg):
    num = input(msg)
    while not num.isnumeric():
        print("Erro!")
        num = input(msg)
    return int(num)

qtd =  verifica_numero("Diga a qtd de vinhos: ")
ano = verifica_numero("Diga seu ano de nascimento")

qtd = input("Diga a qtd de vinhos: ")
while not qtd.isnumeric():
    qtd = input("Diga a qtd de vinhos: ")
qtd = int(qtd)

ano = input("Diga seu ano de nascimento: ")
while not ano.isnumeric():
    ano = input("Diga seu ano de nascimento: ")
ano = int(ano)
'''


'''
def calcular_media(lista):
    soma = 0
    for num in lista:
        soma += num

    media = soma / len(lista)
    return media

lista = [1, 88, 56, 33, 2, 9]
print(calcular_media(lista))


notas = [10,7,8,5]
media = calcular_media(notas)
print(media)
'''

'''
lista = [3,1,2]
maior = lista[0]
for i in range(len(lista)):
    if lista[i] > maior:
        maior = lista[i]
print(f"O maior elemento da lista é {maior}")

maior = lista[0]
if lista[1] > maior:
    maior = lista[1]
if lista[2] > maior:
    maior = lista[2]
'''

'''
lista = [3,1,2]

def indice_maior(lista):
    local_maior = 0
    maior = lista[local_maior]
    for i in range(len(lista)):
        if lista[i] > maior:
            maior = lista[i]
            local_maior = i
    return local_maior

print(indice_maior(lista))


def indice_menor(lista):
    local_menor = 0
    maior = lista[local_menor]
    for i in range(len(lista)):
        if lista[i] > maior:
            menor = lista[i]
            local_menor = i
    return local_menor

print(indice_menor(lista))
'''
'''
profs = ['leandro', 'danilo', 'cidade', 'demetrius', 'lucas', 'aurelio', 'jessica']
materias = ['storinha', 'python', 'front', 'duina', 'webi', 'swtx', 'calculo']

print("Lista de professores\n",
      *profs, sep='\n')
print("====================================")
escolha = input("Escolha um professor: ")
while escolha not in profs:
    escolha = input("Escolha um professor: ")
    print(profs)

achei = False
for i in range(len(profs)):
    if profs[i] == escolha:
        print(f"Voce escolheu {profs[i]} e ele leciona a materia de {materias[i]}")
        break
'''

'''
bebidas = ['suco', 'refri', 'vinho', 'cerveja', 'licor', 'energetico']

def escolher_opcao(lista, msg):
    opcoes = '\n'.join(lista)
    escolha = input(f"{msg}\n{opcoes}\n->")
    while not escolha in lista:
        print("Erro!")
        escolha = input(f"{msg}\n{opcoes}\n->")
    return escolha


bebidaEscolhida = (escolher_opcao(bebidas, "Qual bebida voce deseja comprar?\n->"))
print(f"A bebida escolhida foi {bebidaEscolhida}")
'''