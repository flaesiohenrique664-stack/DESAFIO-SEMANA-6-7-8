"""
Desafio Sprint 6 - Sistema Bancário Orientado a Objetos
Execute com: python main.py
"""

from abc import ABC, abstractmethod
import re


class Cliente:
    """Representa um cliente do banco."""

    def __init__(self, nome: str, email: str):
        self.nome = nome
        self.email = email

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome não pode ficar vazio.")
        self._nome = valor.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, valor: str) -> None:
        if not isinstance(valor, str) or not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+", valor
        ):
            raise ValueError("E-mail inválido.")
        self._email = valor.lower()

    def __str__(self) -> str:
        return f"Cliente: {self.nome} | E-mail: {self.email}"

    def __repr__(self) -> str:
        return f"Cliente(nome={self.nome!r}, email={self.email!r})"

    def __eq__(self, outro) -> bool:
        return isinstance(outro, Cliente) and self.email == outro.email


class Conta(ABC):
    """Classe abstrata que define o comportamento comum das contas."""

    def __init__(self, numero: int, titular: Cliente, saldo: float = 0.0):
        if not isinstance(numero, int) or numero <= 0:
            raise ValueError("O número da conta deve ser um inteiro positivo.")
        if not isinstance(titular, Cliente):
            raise TypeError("O titular deve ser um objeto Cliente.")
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    @property
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("O saldo deve ser numérico.")
        if valor < 0:
            raise ValueError("O saldo não pode ser negativo.")
        self._saldo = round(float(valor), 2)

    def depositar(self, valor: float) -> None:
        """Adiciona um valor positivo ao saldo."""
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("O depósito deve ser numérico.")
        if valor <= 0:
            raise ValueError("O depósito deve ser maior que zero.")
        self.saldo = self.saldo + valor

    def sacar(self, valor: float) -> None:
        """Retira dinheiro se houver saldo suficiente."""
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("O saque deve ser numérico.")
        if valor <= 0:
            raise ValueError("O saque deve ser maior que zero.")
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo = self.saldo - valor

    @abstractmethod
    def calcular_beneficio_mensal(self) -> float:
        """Calcula o benefício mensal específico de cada tipo de conta."""

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__} nº {self.numero} | "
            f"Titular: {self.titular.nome} | Saldo: R$ {self.saldo:.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(numero={self.numero!r}, "
            f"titular={self.titular!r}, saldo={self.saldo!r})"
        )

    def __eq__(self, outra) -> bool:
        return isinstance(outra, Conta) and self.numero == outra.numero

    def __lt__(self, outra) -> bool:
        if not isinstance(outra, Conta):
            return NotImplemented
        return self.saldo < outra.saldo


class ContaCorrente(Conta):
    """Conta que possui uma tarifa mensal de manutenção."""

    def __init__(
        self, numero: int, titular: Cliente, saldo: float = 0.0,
        tarifa_mensal: float = 12.0
    ):
        super().__init__(numero, titular, saldo)
        self.tarifa_mensal = tarifa_mensal

    @property
    def tarifa_mensal(self) -> float:
        return self._tarifa_mensal

    @tarifa_mensal.setter
    def tarifa_mensal(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("A tarifa deve ser numérica.")
        if valor < 0:
            raise ValueError("A tarifa não pode ser negativa.")
        self._tarifa_mensal = round(float(valor), 2)

    def calcular_beneficio_mensal(self) -> float:
        """Retorna o custo mensal da conta corrente."""
        return -self.tarifa_mensal


class ContaPoupanca(Conta):
    """Conta que gera rendimento mensal percentual."""

    def __init__(
        self, numero: int, titular: Cliente, saldo: float = 0.0,
        taxa_rendimento: float = 0.01
    ):
        super().__init__(numero, titular, saldo)
        self.taxa_rendimento = taxa_rendimento

    @property
    def taxa_rendimento(self) -> float:
        return self._taxa_rendimento

    @taxa_rendimento.setter
    def taxa_rendimento(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("A taxa deve ser numérica.")
        if not 0 <= valor <= 1:
            raise ValueError("A taxa deve estar entre 0 e 1.")
        self._taxa_rendimento = float(valor)

    def calcular_beneficio_mensal(self) -> float:
        """Calcula o rendimento mensal da poupança."""
        return round(self.saldo * self.taxa_rendimento, 2)


class Banco:
    """Gerencia clientes e contas; possui listas desses objetos (composição)."""

    def __init__(self, nome: str):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do banco não pode ficar vazio.")
        self.nome = nome.strip()
        self.clientes = []
        self.contas = []

    def adicionar_cliente(self, cliente: Cliente) -> None:
        if not isinstance(cliente, Cliente):
            raise TypeError("É necessário informar um Cliente.")
        if cliente not in self.clientes:
            self.clientes.append(cliente)

    def adicionar_conta(self, conta: Conta) -> None:
        if not isinstance(conta, Conta):
            raise TypeError("É necessário informar uma conta válida.")
        if any(c.numero == conta.numero for c in self.contas):
            raise ValueError("Já existe uma conta com esse número.")
        self.adicionar_cliente(conta.titular)
        self.contas.append(conta)

    def buscar_conta(self, numero: int) -> Conta:
        for conta in self.contas:
            if conta.numero == numero:
                return conta
        raise LookupError("Conta não encontrada.")

    def __str__(self) -> str:
        return (
            f"Banco {self.nome} | Clientes: {len(self.clientes)} | "
            f"Contas: {len(self.contas)}"
        )

    def __repr__(self) -> str:
        return f"Banco(nome={self.nome!r})"


def demonstracao() -> None:
    """Cria objetos, demonstra polimorfismo e trata entradas inválidas."""
    banco = Banco("Banco Sprint")

    # 3 instâncias de Cliente.
    clientes = [
        Cliente("Ana Souza", "ana@email.com"),
        Cliente("Bruno Lima", "bruno@email.com"),
        Cliente("Carla Santos", "carla@email.com"),
    ]

    # 7 instâncias de contas: total de 10 objetos entre clientes e contas.
    contas = [
        ContaCorrente(1001, clientes[0], 1500, 12),
        ContaPoupanca(1002, clientes[0], 2500, 0.01),
        ContaCorrente(1003, clientes[1], 800, 10),
        ContaPoupanca(1004, clientes[1], 3000, 0.015),
        ContaCorrente(1005, clientes[2], 1200, 8),
        ContaPoupanca(1006, clientes[2], 1800, 0.012),
        ContaPoupanca(1007, clientes[0], 500, 0.01),
    ]

    for cliente in clientes:
        banco.adicionar_cliente(cliente)
    for conta in contas:
        banco.adicionar_conta(conta)

    print("=== SISTEMA BANCÁRIO ===")
    print(banco)
    print("\n=== CONTAS CADASTRADAS ===")
    for conta in banco.contas:
        print(conta)

    print("\n=== POLIMORFISMO ===")
    print("A mesma chamada produz resultados diferentes conforme a classe:")
    for conta in banco.contas:
        beneficio = conta.calcular_beneficio_mensal()
        print(f"Conta {conta.numero}: benefício mensal = R$ {beneficio:.2f}")

    print("\n=== OPERAÇÕES ===")
    contas[0].depositar(200)
    contas[1].sacar(100)
    print(f"Após operações: {contas[0]}")
    print(f"Após operações: {contas[1]}")

    print("\n=== ORDENAÇÃO POR SALDO (__lt__) ===")
    for conta in sorted(banco.contas):
        print(f"Conta {conta.numero}: R$ {conta.saldo:.2f}")

    print("\n=== TRATAMENTO DE ERROS ===")
    try:
        clientes[0].email = "email-invalido"
    except ValueError as erro:
        print(f"E-mail: {erro}")

    try:
        contas[0].saldo = -50
    except ValueError as erro:
        print(f"Saldo: {erro}")

    try:
        contas[1].sacar(999999)
    except ValueError as erro:
        print(f"Saque: {erro}")

    try:
        banco.adicionar_conta(ContaCorrente(1001, clientes[1], 100))
    except ValueError as erro:
        print(f"Cadastro: {erro}")

    print("\n=== REPRESENTAÇÃO (__repr__) ===")
    print(repr(clientes[0]))
    print(repr(contas[0]))
    print(repr(banco))


if __name__ == "__main__":
    demonstracao()
