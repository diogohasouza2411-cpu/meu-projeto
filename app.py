#Importanto a Biblioteca "os" do python
import os

def exibir_nome_do_programa():
    print("""
𝕊𝕒𝕓𝕠𝕣 𝔼𝕩𝕡𝕣𝕖𝕤𝕤
""")

def exibir_opcoes():
#print é usado para exibir mensagens no console
    print ('1. Cadastrar restaurante')
    print ('2. Listar restaurantes')
    print ('3. Ativar restaurante')
    print ('4. Sair\n') 

#input é usado para receber dados que o usuário digitará no console
#opcao_escolhida é uma variavel que irá armazenar o valor digitado pelo usuário

#Função é um bloco de codigo que irá executar uma determinada ação
#def é o comando para a iniciar a função
def finalizar_app():
# o "os.system('cls')" é utilizado para limpar a tela
    os.system('cls')
    print('Finalizando o app\n')



def escolher_opcao():
#if, elsif e else
    opcao_escolhida = int(input('escolha uma opção:'))
    #int(input()) é utilizado para converter para uma string para int
    
    if opcao_escolhida == 1:
        print ('Cadastrar restaurante')
    elif opcao_escolhida == 2:
        print ('Listar restaurantes')
    elif opcao_escolhida == 3:
        print ('Ativar restaurante')
    else:
        finalizar_app()


def main():
        exibir_nome_do_programa()
        exibir_opcoes()
        escolher_opcao()
        
#Main é uma função principal, é usado para organizar as funções
if __name__ == '__main__':
    main()