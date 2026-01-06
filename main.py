from src.hero import Hero


def main():
    # Criando heróis de diferentes tipos
    heroi1 = Hero("Gandalf", 1000, "mago")
    heroi2 = Hero("Aragorn", 87, "guerreiro")
    heroi3 = Hero("Bruce Lee", 32, "monge")
    heroi4 = Hero("Hanzo", 25, "ninja")

    # Testando o método atacar
    heroi1.atacar()
    heroi2.atacar()
    heroi3.atacar()
    heroi4.atacar()


if __name__ == "__main__":
    main()
