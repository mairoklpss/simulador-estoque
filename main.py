estoque = {"mouse" : 10}

while True:
    # Exibe o menu a cada nova ação.
    print(
        '''
        1 - Entrada de Produto
        2 - Saída de Produto
        3 - Ver estoque
        4 - Sair
        '''
        )

    # Lê a opção escolhida pelo usuário.
    escolha_usuario = input("Escreva o número da ação desejada: ")

    # Entrada: adiciona quantidade a um produto já existente ou cadastra um novo.
    if escolha_usuario == "1":
        produto = input("\nNome do produto: ").lower()

        # Antes de alterar, confirma a entrada caso o produto já exista no estoque.
        if produto in estoque:
            while True:
                print(
                    '''
                    1 - Sim, quero adicionar mais desse produto
                    2 - Não, cancelar entrada
                    '''
                    )
                confirma_entrada = input(f"{produto} já está cadastrado no estoque, deseja continuar? (escolha uma das opções acima): ")
                if confirma_entrada == "1":
                    quantidade = int(input("Quantidade: "))
                    estoque[produto] += quantidade    
                    print("\nAdicionado com sucesso!") 
                    break
                elif confirma_entrada == "2":
                    print("\nEntrada cancelada.") 
                    break
                else:
                    print("\nAção inválida. Tente Novamente.")

        # Para um produto novo, cria uma chave no estoque com a quantidade informada.
        else:
            quantidade = int(input("Quantidade: "))
            estoque[produto] = quantidade 
            print("\nAdicionado com sucesso!") 

    # Saída: verifica a quantidade disponível antes de remover produtos.
    elif escolha_usuario == "2":
        # Mostra os itens disponíveis antes de pedir qual produto será retirado.
        print("\nEstoque:")
        
        if estoque:
            for produto, quantidade in estoque.items():
                print(f"• {produto}: {quantidade}")
        else:
            print("\nEstoque vazio.")

        produto = input("\nNome do produto: ").lower()
        quantidade = int(input("Quantidade: "))

        # Se não houver estoque suficiente, oferece uma nova quantidade ou cancelamento.
        while produto in estoque and estoque[produto] < quantidade:
            
            # Guarda a quantidade atual para informar ao usuário o limite disponível.
            qtd_produto_estoque = estoque[produto]

            while True:
                print(
                    '''
                    1 - Sim
                    2 - Não, cancelar saída
                    '''
                    )
                confirma_entrada = input(f"Quantidade insuficiente. Há apenas {qtd_produto_estoque} em estoque, deseja tentar novamente? (escolha uma das opções acima): ")

                # Uma nova tentativa permite digitar outra quantidade menor ou igual ao estoque.
                if confirma_entrada == "1":
                    quantidade = int(input("Quantidade: "))
                    # Após uma quantidade válida, encerra esta etapa e segue para a confirmação final.
                    if estoque[produto] >= quantidade:
                        break
                elif confirma_entrada == "2":
                    print("\nSaída cancelada.") 
                    break
                elif confirma_entrada not in ("1", "2"):   
                    print("\nAção inválida. Tente Novamente.")
            break

        # Com estoque suficiente, solicita confirmação antes de efetuar a retirada.
        if produto in estoque and estoque[produto] >= quantidade:
            while True:
                print(
                    '''
                    1 - Sim
                    2 - Não, cancelar saída
                    '''
                    )
                confirma_entrada = input(f"{quantidade} de {produto} será retirado do estoque, deseja continuar? (escolha uma das opções acima): ")
                if confirma_entrada == "1":
                    estoque[produto] -= quantidade    
                    print("\nRemovido com sucesso!") 
                    break
                elif confirma_entrada == "2":
                    print("\nSaída cancelada.") 
                    break
                else:
                    print("\nAção inválida. Tente Novamente.")

    # Consulta: lista todos os produtos e suas quantidades sem alterar o estoque.
    elif escolha_usuario == "3":
        print("\nEstoque:")

        # Trata o estoque vazio separadamente para evitar uma listagem sem conteúdo.
        if estoque:
            for produto, quantidade in estoque.items():
                print(f"• {produto}: {quantidade}")
        else:
            print("\nEstoque vazio.")

    # Encerra o laço principal e finaliza o sistema.
    elif escolha_usuario == "4":
        print("\nSistema encerrado")
        break
    # Qualquer opção fora do menu recebe uma mensagem de erro.
    else:
        print("\nAção inválida. Tente Novamente.")