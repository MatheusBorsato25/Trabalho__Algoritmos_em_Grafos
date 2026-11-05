from Cria_Grafo import cria_grafo


def main():

    with open("shrines.json", "r") as arquivo:
        grafo = cria_grafo(arquivo=arquivo)

        print(grafo.get_vertices())


if __name__ == "__main__":
    main()
