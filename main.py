from abc import ABC, abstractmethod
import re


class ItemBiblioteca(ABC):
    """Classe abstrata que representa um item genérico da biblioteca."""

    def __init__(self, codigo: str, titulo: str, autor: str, preco_base: float):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.preco_base = preco_base

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str):
        if not re.match(r"^[A-Z]{3}-\d{4}$", valor):
            raise ValueError(f"Código '{valor}' inválido. Use o padrão 'AAA-0000'.")
        self._codigo = valor

    @property
    def titulo(self) -> str:
        return self._titulo

    @titulo.setter
    def titulo(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("O título não pode ser vazio.")
        self._titulo = valor.strip()

    @property
    def autor(self) -> str:
        return self._autor

    @autor.setter
    def autor(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("O autor não pode ser vazio.")
        self._autor = valor.strip()

    @property
    def preco_base(self) -> float:
        return self._preco_base

    @preco_base.setter
    def preco_base(self, valor: float):
        if valor <= 0:
            raise ValueError("O preço base deve ser maior que zero.")
        self._preco_base = float(valor)

    @abstractmethod
    def calcular_preco_final(self) -> float:
        """Calcula o preço final considerando taxas ou descontos específicos."""
        pass

    def __str__(self) -> str:
        return f"[{self.codigo}] {self.titulo} - {self.autor} (R$ {self.calcular_preco_final():.2f})"

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(codigo={self.codigo!r}, "
            f"titulo={self.titulo!r}, autor={self.autor!r}, preco_base={self.preco_base!r})"
        )

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, ItemBiblioteca):
            return NotImplemented
        return self.codigo == outro.codigo

    def __lt__(self, outro: object) -> bool:
        if not isinstance(outro, ItemBiblioteca):
            return NotImplemented
        return self.calcular_preco_final() < outro.calcular_preco_final()


class LivroFisico(ItemBiblioteca):
    """Representa um livro físico com acréscimo de frete baseado no peso."""

    def __init__(self, codigo: str, titulo: str, autor: str, preco_base: float, peso_kg: float):
        super().__init__(codigo, titulo, autor, preco_base)
        self.peso_kg = peso_kg

    @property
    def peso_kg(self) -> float:
        return self._peso_kg

    @peso_kg.setter
    def peso_kg(self, valor: float):
        if valor <= 0:
            raise ValueError("O peso do livro deve ser maior que zero.")
        self._peso_kg = float(valor)

    def calcular_preco_final(self) -> float:
        # Frete de R$ 12,00 por kg
        frete = self.peso_kg * 12.0
        return self.preco_base + frete

    def __str__(self) -> str:
        return f"📘 Físico | {super().__str__()} | Peso: {self.peso_kg}kg"


class Ebook(ItemBiblioteca):
    """Representa um livro digital com desconto promocional de 15%."""

    FORMATOS_VALIDOS = {"EPUB", "PDF", "MOBI"}

    def __init__(self, codigo: str, titulo: str, autor: str, preco_base: float, formato: str):
        super().__init__(codigo, titulo, autor, preco_base)
        self.formato = formato

    @property
    def formato(self) -> str:
        return self._formato

    @formato.setter
    def formato(self, valor: str):
        formato_upper = valor.strip().upper()
        if formato_upper not in self.FORMATOS_VALIDOS:
            raise ValueError(f"Formato inválido. Escolha entre: {self.FORMATOS_VALIDOS}")
        self._formato = formato_upper

    def calcular_preco_final(self) -> float:
        return self.preco_base * 0.85

    def __str__(self) -> str:
        return f"📱 E-book ({self.formato}) | {super().__str__()}"


class Audiolivro(ItemBiblioteca):
    """Representa um audiolivro com taxa de narração para obras longas."""

    def __init__(self, codigo: str, titulo: str, autor: str, preco_base: float, duracao_horas: float):
        super().__init__(codigo, titulo, autor, preco_base)
        self.duracao_horas = duracao_horas

    @property
    def duracao_horas(self) -> float:
        return self._duracao_horas

    @duracao_horas.setter
    def duracao_horas(self, valor: float):
        if valor <= 0:
            raise ValueError("A duração em horas deve ser positiva.")
        self._duracao_horas = float(valor)

    def calcular_preco_final(self) -> float:
        taxa_narracao = 10.0 if self.duracao_horas > 10 else 0.0
        return self.preco_base + taxa_narracao

    def __str__(self) -> str:
        return f"🎧 Audiolivro ({self.duracao_horas}h) | {super().__str__()}"


class Catalogo:
    """Classe que gerencia uma coleção de itens utilizando Composição."""

    def __init__(self, nome: str, itens: list[ItemBiblioteca] | None = None):
        self.nome = nome
        self._itens: list[ItemBiblioteca] = list(itens) if itens is not None else []

    def adicionar_item(self, item: ItemBiblioteca):
        if not isinstance(item, ItemBiblioteca):
            raise TypeError("Apenas instâncias de ItemBiblioteca podem ser adicionadas.")
        if item in self._itens:
            raise ValueError(f"O item com código {item.codigo} já existe no catálogo.")
        self._itens.append(item)

    def listar_itens(self):
        print(f"\n=== {self.nome.upper()} ({len(self._itens)} itens) ===")
        for item in self._itens:
            print(item)

    def calcular_valor_total(self) -> float:
        return sum(item.calcular_preco_final() for item in self._itens)

    def ordenar_por_preco(self) -> list[ItemBiblioteca]:
        return sorted(self._itens)

    def __str__(self) -> str:
        return f"Catálogo '{self.nome}' com {len(self._itens)} itens cadastrados."



if __name__ == "__main__":
    catalogo = Catalogo("Acervo Principal 2026")
    itens_iniciais = [
        LivroFisico("FIS-1001", "Clean Code", "Robert C. Martin", 90.0, 0.8),
        LivroFisico("FIS-1002", "Arquitetura Limpa", "Robert C. Martin", 85.0, 0.7),
        LivroFisico("FIS-1003", "O Programador Pragmático", "Andrew Hunt", 95.0, 0.6),
        LivroFisico("FIS-1004", "Domain-Driven Design", "Eric Evans", 120.0, 1.1),
        Ebook("EBK-2001", "Python Fluente", "Luciano Ramalho", 110.0, "EPUB"),
        Ebook("EBK-2002", "Padrões de Projeto", "Erich Gamma", 100.0, "PDF"),
        Ebook("EBK-2003", "Entendendo Algoritmos", "Aditya Bhargava", 60.0, "MOBI"),
        Audiolivro("AUD-3001", "O Projeto Fênix", "Gene Kim", 70.0, 14.5),
        Audiolivro("AUD-3002", "Hábitos Atômicos", "James Clear", 55.0, 5.5),
        Audiolivro("AUD-3003", "Sapiens", "Yuval Noah Harari", 80.0, 15.0),
    ]
    for item in itens_iniciais:
        catalogo.adicionar_item(item)


    catalogo.listar_itens()
    print(f"\nValor total do acervo (cálculo polimórfico): R$ {catalogo.calcular_valor_total():.2f}")

    print("\n--- Ordenação por Preço Final (__lt__) ---")
    for item in catalogo.ordenar_por_preco()[:3]:
        print(f"Mais barato: {item}")

    copia_clean_code = LivroFisico("FIS-1001", "Clean Code (2ª Ed)", "Robert C. Martin", 90.0, 0.8)
    print(f"\nComparação de igualdade (__eq__) pelo código: {itens_iniciais[0] == copia_clean_code}")
    print(f"Representação técnica (__repr__): {repr(itens_iniciais[4])}")

    print("\n--- Testando Validações e Exceções ---")
    casos_invalidos = [
        ("Código fora do padrão", lambda: Ebook("12345", "Livro Teste", "Autor", 50.0, "PDF")),
        ("Preço negativo", lambda: LivroFisico("FIS-9999", "Livro Teste", "Autor", -10.0, 0.5)),
        ("Formato de e-book inválido", lambda: Ebook("EBK-9999", "Livro Teste", "Autor", 50.0, "DOCX")),
        ("Duração negativa no audiolivro", lambda: Audiolivro("AUD-9999", "Livro Teste", "Autor", 50.0, -2.0)),
        ("Item duplicado no catálogo", lambda: catalogo.adicionar_item(itens_iniciais[0])),
    ]

    for descricao, operacao in casos_invalidos:
        try:
            operacao()
        except ValueError as erro:
            print(f"[Bloqueado com sucesso - {descricao}]: {erro}")