numeros = [1,2,3,4,5,6,7,8,9,10]
nomes = ['Jaqueline','Julia', 'Nicole', 'Gomes']
anos = [2008, 2026]


print('Listando todos os nomes RS\n')
for nome in nomes:
    print(f'.{nome}')

#range(1, 11, 2)1 — Início: começa no número 1. 11 — Limite: não inclui o número 11. 2 — Passo: aumenta de 2 em 2.
soma_impares = 0
for i in range(1, 11, 2):
    soma_impares += i
print(soma_impares)

for i in range(10, 0, -1):
    print(i)

numero_tabuada = int(input("Digite um número para a tabuada: "))
for i in range(1, 11):
    resultado = numero_tabuada * i
    print(f"{numero_tabuada} x {i} = {resultado}")