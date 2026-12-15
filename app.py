#Importanto a Biblioteca "os" do python
import os

print("""
𝕊𝕒𝕓𝕠𝕣 𝔼𝕩𝕡𝕣𝕖𝕤𝕤
""")

#print é usado para exibir mensagens no console


print ('1. Cadastrar restaurante')
print ('2. Listar restaurantes')
print ('3. Ativar restaurante')
print ('4. Sair\n') 

#input é usado para receber dados que o usuário digitará no console
#opcao_escolhida é uma variavel que irá armazenar o valor digitado pelo usuário

opcao_escolhida = int(input('escolha uma opção:'))
#int(input()) é utilizado para converter para uma string para int
print(type(opcao_escolhida))
#type é pra saber o tipo do valor
print(type(1))

#Função é um bloco de codigo que irá executar uma determinada ação
#def é o comando para a iniciar a função
def finalizar_app():

# o "os.system('cls')" é utilizado para limpar a tela
    os.system('cls')
    print('Finalizando o app\n')


#if, elsif e else
if opcao_escolhida == 1:
    print ('Cadastrar restaurante')
elif opcao_escolhida == 2:
    print ('Listar restaurantes')
elif opcao_escolhida == 3:
    print ('Ativar restaurante')
else:
    finalizar_app()



