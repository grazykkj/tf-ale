class Animal:
    def __init__(self, nome: str, idade: int) -> None:
        self.nome = nome
        self.idade = idade

    def emitir_som(self) -> str:
        return "O animal emite um som."

    def apresentar(self) -> str:
        return f"Olá, sou {self.nome} e tenho {self.idade} anos."

    def __str__(self) -> str:
        return self.apresentar()

class Cachorro(Animal):
    def __init__(self, nome: str, idade: int, raca: str) -> None:
        super().__init__(nome, idade)
        self.raca = raca

    def emitir_som(self) -> str:
        return "Au! Au!"

    def idade_em_anos_humanos(self) -> int:
        return self.idade * 7

class Gato(Animal):
    def __init__(self, nome: str, idade: int, cor_pelo: str) -> None:
        super().__init__(nome, idade)
        self.cor_pelo = cor_pelo

    def emitir_som(self) -> str:
        return "Miau!"

class Vaca(Animal):
    def __init__(self, nome: str, idade: int, producao_leite_litros: float) -> None:
        super().__init__(nome, idade)
        self._producao_leite_litros = producao_leite_litros

    def emitir_som(self) -> str:
        return "Muuu!"

    @property
    def producao_leite(self) -> float:
        return self._producao_leite_litros

    def obter_producao_leite(self) -> float:
        return self._producao_leite_litros

    def registrar_ordenha(self, litros: float) -> None:
        # agora acumulamos a ordenha aos litros existentes
        self._producao_leite_litros += litros

if __name__ == "__main__":
    cachorro = Cachorro("Rex", 3, "Labrador")
    gato = Gato("Mimi", 5, "Branco")
    vaca = Vaca("Mimosa", 7, 25.5)

    print(cachorro.apresentar())
    print(gato.apresentar())
    print(vaca.apresentar())

    print(cachorro.emitir_som())
    print(gato.emitir_som())
    print(vaca.emitir_som())

    print(f"Produção de leite atual: {vaca.obter_producao_leite()} litros")
    vaca.registrar_ordenha(2.5)
    print(f"Produção de leite após ordenha: {vaca.obter_producao_leite()} litros")

    print(f"{cachorro.nome} em anos humanos: {cachorro.idade_em_anos_humanos()}")