<div align="center">

# Simulador de Estoque

**Um pequeno centro de controle de inventário, direto no terminal.**

Gerencie entradas e retiradas, consulte quantidades disponíveis e acompanhe cada ação em uma interface colorida feita em Python.

</div>

---

## Sobre o projeto

O Simulador de Estoque é um projeto de linha de comando criado para praticar fundamentos de Python em um cenário simples e familiar: o controle de produtos de um estoque.

A aplicação apresenta um menu interativo para cadastrar produtos, somar unidades ao estoque, retirar quantidades disponíveis e consultar os itens registrados. Durante uma retirada, o usuário pode revisar a operação e tentar outra quantidade quando o saldo não for suficiente.

## O que já dá para fazer

- **Registrar entradas:** cadastrar um produto novo ou adicionar unidades a um produto existente.
- **Retirar produtos:** informar o item e a quantidade, revisar a retirada e confirmar ou cancelar.
- **Evitar retiradas acima do saldo:** quando a quantidade solicitada excede o estoque, o sistema informa o saldo e permite uma nova tentativa.
- **Consultar o inventário:** visualizar os produtos e suas quantidades, inclusive quando o estoque está vazio.
- **Navegar por um menu interativo:** escolher as ações e encerrar o programa pelo próprio terminal.
- **Ler uma interface mais clara:** cores ANSI destacam opções, prompts, confirmações e mensagens de resultado.

## Como executar

Você precisa ter o **Python 3** instalado. O projeto não utiliza bibliotecas externas.

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/mairoklpss/simulador-estoque.git
   cd simulador-estoque
   ```

2. Inicie o simulador:

   ```bash
   python3 main.py
   ```

   No Windows, se `python3` não estiver disponível, use:

   ```powershell
   python main.py
   ```

## Menu do simulador

| Opção | Ação | Resultado |
|:---:|---|---|
| `1` | Entrada de produto | Cadastra um produto ou soma unidades ao saldo existente. |
| `2` | Saída de produto | Mostra o estoque, solicita o item e a quantidade e confirma a retirada. |
| `3` | Ver estoque | Exibe todos os produtos e as respectivas quantidades. |
| `4` | Sair | Encerra o programa. |

## Um detalhe importante

O estoque começa com um item de exemplo: **10 unidades de mouse**. Os dados são guardados somente enquanto o programa está em execução. Ao fechar e iniciar novamente, o estoque volta ao valor inicial; ainda não há gravação em arquivo ou banco de dados.

As cores da interface usam sequências ANSI. Elas aparecem corretamente na maioria dos terminais modernos; em terminais sem suporte a ANSI, o conteúdo continua disponível, mas pode aparecer sem cores.

## Feito para aprender, pronto para evoluir

Este projeto é uma base prática para explorar estruturas de controle, dicionários, entrada de dados, validações e organização de uma aplicação interativa em Python. Como próximos passos, o simulador pode evoluir com persistência dos dados, validação de entradas numéricas e separação da lógica em funções.

---

<div align="center">

Feito com Python e vontade de aprender.

</div>
