from modelagem.Cria_Grafo import cria_grafo
from modelagem.Exibe_Grafo import ExibirGrafo

def main():

    with open("modelagem/shrines.json", "r") as arquivo:
        grafo = cria_grafo(arquivo=arquivo)

        print(grafo.get_vertices())

        exibe_grafo = ExibirGrafo(grafo)

        exibe_grafo.exibe_grafo()


if __name__ == "__main__":
    main()
