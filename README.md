# Desafio Sprint 6 — Sistema Bancário em Python

## Descrição

Projeto de demonstração de Programação Orientada a Objetos (POO), desenvolvido em Python. O sistema permite cadastrar clientes e contas bancárias, realizar depósitos e saques, consultar contas e calcular benefícios mensais de diferentes modalidades.

## Como executar

1. Tenha o Python 3 instalado.
2. Baixe ou clone este repositório.
3. No terminal, entre na pasta do projeto.
4. Execute:

```bash
python main.py
```

O projeto utiliza apenas recursos da biblioteca padrão do Python.

## Modelagem das classes

O sistema possui cinco classes:

- `Cliente`: guarda nome e e-mail do titular.
- `Conta`: classe abstrata com atributos e operações comuns às contas.
- `ContaCorrente`: especialização de `Conta`, com tarifa mensal.
- `ContaPoupanca`: especialização de `Conta`, com taxa de rendimento.
- `Banco`: gerencia clientes e contas cadastrados.

### Diagrama de classes

```mermaid
classDiagram
    class Cliente {
        -str _nome
        -str _email
        +__init__(nome, email)
        +nome
        +email
        +__str__()
        +__repr__()
    }

    class Conta {
        <<abstract>>
        -int numero
        -Cliente titular
        -float _saldo
        +__init__(numero, titular, saldo)
        +saldo
        +depositar(valor)
        +sacar(valor)
        +calcular_beneficio_mensal()* float
        +__str__()
        +__repr__()
        +__eq__(outra)
        +__lt__(outra)
    }

    class ContaCorrente {
        -float _tarifa_mensal
        +__init__(numero, titular, saldo, tarifa_mensal)
        +calcular_beneficio_mensal() float
    }

    class ContaPoupanca {
        -float _taxa_rendimento
        +__init__(numero, titular, saldo, taxa_rendimento)
        +calcular_beneficio_mensal() float
    }

    class Banco {
        -str nome
        -list clientes
        -list contas
        +adicionar_cliente(cliente)
        +adicionar_conta(conta)
        +buscar_conta(numero)
        +__str__()
        +__repr__()
    }

    Conta <|-- ContaCorrente
    Conta <|-- ContaPoupanca
    Banco o-- Cliente
    Banco o-- Conta
    Conta --> Cliente : titular
```

## Decisões de modelagem: herança e composição

A herança foi utilizada entre `Conta`, `ContaCorrente` e `ContaPoupanca` porque uma conta corrente e uma conta poupança **são tipos de conta**. A classe abstrata `Conta` concentra os dados e comportamentos comuns, evitando repetição. As classes filhas reutilizam o construtor da classe mãe com `super().__init__()` e implementam de maneira própria o método abstrato `calcular_beneficio_mensal()`.

A composição foi utilizada em `Banco`, que **possui** clientes e contas. Um banco gerencia esses objetos, mas não é um cliente nem uma conta. A classe `Conta` também mantém uma referência ao objeto `Cliente` que representa seu titular.

## Encapsulamento e validações com `@property`

As propriedades protegem os atributos e impedem valores inválidos:

- `Cliente.nome`: não aceita texto vazio.
- `Cliente.email`: verifica um formato básico de e-mail.
- `Conta.saldo`: aceita apenas números e não permite saldo negativo.
- `ContaCorrente.tarifa_mensal`: não aceita valores negativos.
- `ContaPoupanca.taxa_rendimento`: aceita taxas entre `0` e `1` (0% a 100%).

Os construtores atribuem os valores por meio das propriedades. Assim, as mesmas validações são aplicadas durante a criação e durante alterações posteriores.

Os métodos `depositar()` e `sacar()` também validam os valores recebidos. Exceções como `ValueError`, `TypeError` e `LookupError` comunicam operações inválidas.

## Polimorfismo

As duas classes filhas implementam `calcular_beneficio_mensal()`:

- `ContaCorrente` retorna o valor negativo da tarifa mensal.
- `ContaPoupanca` calcula o rendimento com base no saldo e na taxa cadastrada.

Na demonstração, uma lista contém objetos dos dois tipos e o programa percorre essa lista chamando o mesmo método. O resultado muda conforme a classe real de cada objeto.

## Métodos especiais

- `__str__`: representação amigável para exibição.
- `__repr__`: representação voltada à identificação do objeto durante desenvolvimento.
- `__eq__`: compara clientes pelo e-mail e contas pelo número.
- `__lt__`: permite ordenar contas pelo saldo, por exemplo com `sorted()`.

## Testes e demonstração

Ao executar `main.py`, o programa:

1. Cria 3 clientes e 7 contas (10 instâncias de objetos).
2. Cadastra clientes e contas no banco.
3. Exibe as contas.
4. Demonstra o polimorfismo com uma lista de contas de classes diferentes.
5. Realiza depósitos e saques.
6. Ordena as contas pelo saldo.
7. Trata erros de e-mail, saldo negativo, saque acima do saldo e número de conta duplicado.
8. Exibe exemplos de `repr()`.

## Estrutura do projeto

```text
desafio_sprint6/
├── main.py
└── README.md
```
