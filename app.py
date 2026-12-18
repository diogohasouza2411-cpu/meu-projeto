#Importanto a Biblioteca "os" do python
import os

#Lista
restaurantes = ['Pizza', 'Sushi']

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
    exibir_subtitulo('Finalizando o app\n')

def voltar_ao_menu_principal():
    input('\nDigite uma tecla para voltar ao menu principal! ')
    main()


def opcao_invalida():
    print('Opção inválida!\n')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    os.system('cls')
    print(texto)
    print()


def cadastrar_novo_restaurante():
    os.system('cls')
    exibir_subtitulo('Cadastro de novos restaurantes\n')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
# O comenado "append" é utilizado para colocar om valor na lista
    restaurantes.append(nome_do_restaurante)
    print(f'O restaurante: {nome_do_restaurante} foi cadastrado com sucesso! ')
    #Chame o "main" para voltar ao menu principal
    voltar_ao_menu_principal()
#Lista é utilizada para armazenar uma coleção de dados

def listar_restaurantes():
    os.system('cls')
    exibir_subtitulo('Listando todos os restaurantes\n')
    for restaurante in restaurantes:
        print(f'.{restaurante}')
    voltar_ao_menu_principal()

def escolher_opcao():
#if, elsif e else
    try:
        opcao_escolhida = int(input('escolha uma opção:'))
        #int(input()) é utilizado para converter para uma string para int
        
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()    
        elif opcao_escolhida == 2:
            listar_restaurantes() 
        elif opcao_escolhida == 3:
            print ('Ativar restaurante')
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()


def main():
        os.system('cls')
        exibir_nome_do_programa()
        exibir_opcoes()
        escolher_opcao()
        
#Main é uma função principal, é usado para organizar as funções
if __name__ == '__main__':
    main()

