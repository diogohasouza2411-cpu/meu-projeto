#-----------------------------------------------------------------------

pessoa = [{'nome' : 'Jaque', 'idade' : 17, 'cidade' : 'SP'}]

#Atualização de idade

pessoa['idade'] = 31

#adicionar profissão 
pessoa['profissao'] = 'Engenheiro'

#Remoção de Elemento
del pessoa['cidade']

numeros_quadrados = {x: x**2 for x in range(1, 6)}
print(numeros_quadrados)

if 'nome' in pessoa:
    print("A chave 'nome' existe no dicionário.")
else:
    print("A chave  'nome' não existe no dicionário.")