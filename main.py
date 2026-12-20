estoque = {"mouse" : 10}

# Cores ANSI usadas somente para formatar a interface no terminal.
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"

while True:
    # Exibe o menu a cada nova ação.
    print(
        f"\n{CYAN}{BOLD}╭────────────────────────────────────╮\n"
        f"│        SIMULADOR DE ESTOQUE        │\n"
        f"├────────────────────────────────────┤\n"
        f"│  {GREEN}1{CYAN}  {'Entrada de produto':<31}│\n"
        f"│  {BLUE}2{CYAN}  {'Saída de produto':<31}│\n"
        f"│  {YELLOW}3{CYAN}  {'Ver estoque':<31}│\n"
        f"│  {RED}4{CYAN}  {'Sair':<31}│\n"
        f"╰────────────────────────────────────╯{RESET}"
    )

    # Lê a opção escolhida pelo usuário.
    escolha_usuario = input(f"{BOLD}{CYAN}Sua escolha {DIM}›{RESET} ")

    # Entrada: adiciona quantidade a um produto já existente ou cadastra um novo.
    if escolha_usuario == "1":
        produto = input(f"\n{CYAN}Nome do produto {DIM}›{RESET} ").lower()

        # Antes de alterar, confirma a entrada caso o produto já exista no estoque.
        if produto in estoque:
            while True:
                print(
                    f"\n{YELLOW}{BOLD}CONFIRMAR ENTRADA{RESET}\n"
                    f"  {GREEN}[1]{RESET} Adicionar mais deste produto\n"
                    f"  {RED}[2]{RESET} Cancelar entrada"
                )
                confirma_entrada = input(
                    f"{CYAN}{produto} já está cadastrado. Deseja continuar? {DIM}›{RESET} "
                )
                if confirma_entrada == "1":
                    quantidade = int(input(f"{CYAN}Quantidade {DIM}›{RESET} "))
                    estoque[produto] += quantidade    
                    print(f"\n{GREEN}{BOLD}✓ Produto adicionado com sucesso!{RESET}") 
                    break
                elif confirma_entrada == "2":
                    print(f"\n{YELLOW}Entrada cancelada.{RESET}") 
                    break
                else:
                    print(f"\n{RED}Ação inválida. Tente novamente.{RESET}")

        # Para um produto novo, cria uma chave no estoque com a quantidade informada.
        else:
            quantidade = int(input(f"{CYAN}Quantidade {DIM}›{RESET} "))
            estoque[produto] = quantidade 
            print(f"\n{GREEN}{BOLD}✓ Produto adicionado com sucesso!{RESET}") 

    # Saída: verifica a quantidade disponível antes de remover produtos.
    elif escolha_usuario == "2":
        # Mostra os itens disponíveis antes de pedir qual produto será retirado.
        print(f"\n{BLUE}{BOLD}ESTOQUE ATUAL{RESET}")
        
        if estoque:
            for produto, quantidade in estoque.items():
                print(f"  {DIM}•{RESET} {BOLD}{produto}{RESET} {DIM}|{RESET} {YELLOW}{quantidade} unidade(s){RESET}")
        else:
            print(f"  {YELLOW}Estoque vazio.{RESET}")

        produto = input(f"\n{CYAN}Nome do produto {DIM}›{RESET} ").lower()

        # Repete a solicitação até o usuário informar um produto cadastrado.
        while produto not in estoque:
            print(f"\n{RED}{BOLD}{produto}{RESET} {RED}não está disponível no estoque{RESET}")
            produto = input(f"\n{CYAN}Nome do produto {DIM}›{RESET} ").lower()

        quantidade = int(input(f"{CYAN}Quantidade {DIM}›{RESET} "))

        # Se não houver estoque suficiente, oferece uma nova quantidade ou cancelamento.
        while produto in estoque and estoque[produto] < quantidade:
            
            # Guarda a quantidade atual para informar ao usuário o limite disponível.
            qtd_produto_estoque = estoque[produto]

            while True:
                print(
                    f"\n{YELLOW}{BOLD}QUANTIDADE INSUFICIENTE{RESET}\n"
                    f"  Disponível: {BOLD}{qtd_produto_estoque}{RESET}\n"
                    f"  {GREEN}[1]{RESET} Tentar outra quantidade\n"
                    f"  {RED}[2]{RESET} Cancelar saída"
                )
                confirma_entrada = input(
                    f"{CYAN}Deseja tentar novamente? {DIM}›{RESET} "
                )

                # Uma nova tentativa permite digitar outra quantidade menor ou igual ao estoque.
                if confirma_entrada == "1":
                    quantidade = int(input(f"{CYAN}Nova quantidade {DIM}›{RESET} "))
                    # Após uma quantidade válida, encerra esta etapa e segue para a confirmação final.
                    if estoque[produto] >= quantidade:
                        break
                elif confirma_entrada == "2":
                    print(f"\n{YELLOW}Saída cancelada.{RESET}") 
                    break
                elif confirma_entrada not in ("1", "2"):   
                    print(f"\n{RED}Ação inválida. Tente novamente.{RESET}")
            break

        # Com estoque suficiente, solicita confirmação antes de efetuar a retirada.
        if produto in estoque and estoque[produto] >= quantidade:
            while True:
                print(
                    f"\n{YELLOW}{BOLD}CONFIRMAR SAÍDA{RESET}\n"
                    f"  {BOLD}{quantidade}{RESET} unidade(s) de {BOLD}{produto}{RESET} serão retiradas.\n"
                    f"  {GREEN}[1]{RESET} Confirmar retirada\n"
                    f"  {RED}[2]{RESET} Cancelar saída"
                )
                confirma_entrada = input(
                    f"{CYAN}Deseja continuar? {DIM}›{RESET} "
                )
                if confirma_entrada == "1":
                    estoque[produto] -= quantidade    
                    print(f"\n{GREEN}{BOLD}✓ Retirada realizada com sucesso!{RESET}") 
                    break
                elif confirma_entrada == "2":
                    print(f"\n{YELLOW}Saída cancelada.{RESET}") 
                    break
                else:
                    print(f"\n{RED}Ação inválida. Tente novamente.{RESET}")

    # Consulta: lista todos os produtos e suas quantidades sem alterar o estoque.
    elif escolha_usuario == "3":
        print(f"\n{BLUE}{BOLD}ESTOQUE ATUAL{RESET}")

        # Trata o estoque vazio separadamente para evitar uma listagem sem conteúdo.
        if estoque:
            for produto, quantidade in estoque.items():
                print(f"  {DIM}•{RESET} {BOLD}{produto}{RESET} {DIM}|{RESET} {YELLOW}{quantidade} unidade(s){RESET}")
        else:
            print(f"  {YELLOW}Estoque vazio.{RESET}")

    # Encerra o laço principal e finaliza o sistema.
    elif escolha_usuario == "4":
        print(f"\n{CYAN}{BOLD}Sistema encerrado. Até mais!{RESET}")
        break
    # Qualquer opção fora do menu recebe uma mensagem de erro.
    else:
        print(f"\n{RED}Ação inválida. Escolha uma opção de 1 a 4.{RESET}")