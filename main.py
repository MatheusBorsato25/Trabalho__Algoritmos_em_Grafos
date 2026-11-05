from Cria_Grafo import cria_grafo
from Exibe_Grafo import exibe_grafo


def main():

    with open("shrines.json", "r") as arquivo:
        grafo = cria_grafo(arquivo=arquivo)

        print(grafo.get_vertices())

        exibe_grafo(grafo)


if __name__ == "__main__":
    main()
