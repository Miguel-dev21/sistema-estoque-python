print ('--- Gestão de Estoque ---')

estoque = []

def cadastrar_produto(lista_estoque):
        nome = input('Digite o nome do produto: ')
        preço = float(input('Qual o preço do seu produto? : '))
        quantidade = int(input('qual a quantidade em estoque? :  '))
            
        produto = {'nome': nome, 'preço': preço, 'quantidade': quantidade}

        lista_estoque.append(produto)
        print(f'{nome} acionado com sucesso' )

while True:
    
    escolha = input('\n [1] Cadastrar\n [2] Lista\n [3] Editar Lista\n Escolha a opção desejada:')

    if escolha == '1':
          cadastrar_produto(estoque)

    elif escolha == '2':
          print('Estoque atual: ', estoque)
    