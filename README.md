# entregavel-python-6

# 📚 Sistema de Biblioteca Digital — Desafio Sprint 6 (POO em Python)

Projeto desenvolvido para aplicar os pilares da Programação Orientada a Objetos em Python: **Abstração, Encapsulamento, Herança, Polimorfismo e Composição**.

## 📐 Diagrama de Classes

```mermaid
classDiagram
    class ItemBiblioteca {
        <<abstract>>
        -str _codigo
        -str _titulo
        -str _autor
        -float _preco_base
        +calcular_preco_final()* float
        +__str__() str
        +__repr__() str
        +__eq__(outro) bool
        +__lt__(outro) bool
    }

    class LivroFisico {
        -float _peso_kg
        +calcular_preco_final() float
    }

    class Ebook {
        -str _formato
        +calcular_preco_final() float
    }

    class Audiolivro {
        -float _duracao_horas
        +calcular_preco_final() float
    }

    class Catalogo {
        +str nome
        -list~ItemBiblioteca~ _itens
        +adicionar_item(item)
        +listar_itens()
        +calcular_valor_total() float
        +ordenar_por_preco() list
    }

    ItemBiblioteca <|-- LivroFisico : Herança ("é um")
    ItemBiblioteca <|-- Ebook : Herança ("é um")
    ItemBiblioteca <|-- Audiolivro : Herança ("é um")
    Catalogo o-- ItemBiblioteca : Composição ("tem vários")
