from enum import Enum, auto
from algoritmos.Grafo import Grafo, Tipo_Vertice, Tipo_Aresta

Infinito: float = float("inf")

# Cores possíveis dos vértices:
class Cor(Enum):
    BRANCO = auto()
    CINZA = auto()
    PRETO = auto()

def BFS(grafo: Grafo, s: Tipo_Vertice) -> tuple[list[Tipo_Aresta], list[Tipo_Vertice]]:

    for u in grafo.get_vertices():
        if u != s:
            grafo.set_atributo_vertice(u, "distancia", Infinito)
            grafo.set_atributo_vertice(u, "pai", None)
            grafo.set_atributo_vertice(u, "cor", Cor.BRANCO)

    # Seta as características do vértice inicial:
    grafo.set_atributo_vertice(s, "distancia", 0)
    grafo.set_atributo_vertice(s, "pai", None)
    grafo.set_atributo_vertice(s, "cor", Cor.CINZA)

    fila: list[Tipo_Vertice] = []
    fila.append(s)

    arestas_arvore = []
    ordem_descoberta = [s]

    while len(fila) != 0:
        u = fila.pop(0)

        for v in grafo.get_adjacentes_vertice(u):
            if grafo.get_atributo_vertice(v, "cor") == Cor.BRANCO:
                grafo.set_atributo_vertice(v, "distancia", grafo.get_atributo_vertice(u, "distancia") + 1)
                grafo.set_atributo_vertice(v, "pai", u)
                grafo.set_atributo_vertice(v, "cor", Cor.CINZA)
                fila.append(v)

                arestas_arvore.append((u, v))
                ordem_descoberta.append(v)

        grafo.set_atributo_vertice(u, "cor", Cor.PRETO)

    return arestas_arvore, ordem_descoberta


def resultado_bfs(grafo: Grafo) -> None:
    print("\nResultado do BFS:\n")
    for u in grafo.get_vertices():
        d = grafo.get_atributo_vertice(u, "distancia")
        pai = grafo.get_atributo_vertice(u, "pai")
        cor = grafo.get_atributo_vertice(u, "cor")
        print(f"{u}: d = {d}, pai = {pai}, cor = {cor.name}")
    print()


if __name__ == "__main__":

    # Exercício 10 da Lista:
    vertices = list(range(1, 14))
    arestas = [
        (1, 2), (1, 4), (1, 5), (2, 3), (3, 6), (3, 7),
        (4, 5), (5, 12), (5, 13), (6, 7), (6, 13),
        (7, 8), (7, 10), (8, 9), (8, 10), (9, 11),
        (10, 11), (12, 13),
    ]

    grafo = Grafo(False, vertices, arestas)

    BFS(grafo, 7)
    resultado_bfs(grafo)
