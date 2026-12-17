#----------------------------------------------------
#Exercicos

numero = int(input('Digite um numero: '))

if numero % 2 == 0:
        print ('O número digitado é par')
else:
        print ('O número digitado é ímpar')


idade = int(input('Digite susa idade: '))

if idade <= 12:
        print('Criança')
elif idade <= 17:
        print('Adolescente')
else:
       print('Adulto') 

nome = input('Digite seu nome: ')
senha = input('Digite sua senha: ')

if nome == 'Diogo' and senha == 'Aa1234':
    print ('Bem vindo!')
else:
       print('Acesso Negado!')

n1 = int(input('Digite o primero número: '))
n2 = int(input('Digite o segundo número: ')
)
if n1 > 0 and n2 > 0:
       print ('Primeiro Quadrante')
elif n1 < 0 and n2 > 0:
       print('Segundo Quadrante')
elif n1 < 0 and n2 < 0:
       print('Terceiro Quadrante')
elif n1 > 0 and n2 < 0:
       print('Quarto Quadrante')
else:
       print('O ponto está localizado no eixo ou origem')