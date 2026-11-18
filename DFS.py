from enum import Enum, auto
from typing import Tuple

from Grafo import Grafo, Tipo_Aresta, Tipo_Vertice

# Variável global:
tempo: int = 0
arestas_arvore: list[Tipo_Aresta] = []
ordem_descoberta: list[Tipo_Vertice] = []


# Cores possíveis dos vértices:
class Cor(Enum):
    BRANCO = auto()
    CINZA = auto()
    PRETO = auto()


def DFS(grafo: Grafo, vertice_inicial: Tipo_Vertice = None, pesos: dict = None) -> Tuple:

    global tempo, arestas_arvore, ordem_descoberta
    tempo = 0
    arestas_arvore = []
    ordem_descoberta = []
    distancia_total = 0

    lista_vertices: list[Tipo_Vertice] = grafo.get_vertices()
    indice_vertice_inicial: int = lista_vertices.index(vertice_inicial)
    lista_vertices[0], lista_vertices[indice_vertice_inicial] = lista_vertices[indice_vertice_inicial], lista_vertices[0]
    
    for u in lista_vertices:
        grafo.set_atributo_vertice(u, "cor", Cor.BRANCO)
        grafo.set_atributo_vertice(u, "pai", None)

    for u in lista_vertices:
        if grafo.get_atributo_vertice(u, "cor") == Cor.BRANCO:
            dfs_visit(grafo, u)

    if pesos:
        for pai, filho in arestas_arvore:
            peso = pesos.get((pai, filho)) or pesos.get((filho, pai), 0)
            distancia_total += peso
    return arestas_arvore, ordem_descoberta, len(ordem_descoberta), distancia_total


def dfs_visit(grafo: Grafo, u: Tipo_Vertice) -> None:

    global tempo
    tempo += 1
    grafo.set_atributo_vertice(u, "cor", Cor.CINZA)
    grafo.set_atributo_vertice(u, "tempo_descoberta", tempo)

    ordem_descoberta.append(u)

    for v in grafo.get_adjacentes_vertice(u):
        if grafo.get_atributo_vertice(v, "cor") == Cor.BRANCO:
            grafo.set_atributo_vertice(v, "pai", u)
            arestas_arvore.append((u, v))
            dfs_visit(grafo, v)

    grafo.set_atributo_vertice(u, "cor", Cor.PRETO)
    tempo += 1
    grafo.set_atributo_vertice(u, "tempo_termino", tempo)


def resultado_dfs(grafo: Grafo) -> None:
    print("\nResultado do DFS:\n")
    for u in grafo.get_vertices():
        tempo_descoberta = grafo.get_atributo_vertice(u, "tempo_descoberta")
        tempo_termino = grafo.get_atributo_vertice(u, "tempo_termino")
        pai = grafo.get_atributo_vertice(u, "pai")
        cor = grafo.get_atributo_vertice(u, "cor")
        print(f"{u}: d = {tempo_descoberta}, f = {tempo_termino}, pai = {pai}, cor = {cor.name}")
    print()


if __name__ == "__main__":
    # Exercício 13 da Lista:
    vertices = list(range(1, 10))
    arestas = [
        (1, 2),
        (2, 3),
        (2, 4),
        (3, 2),
        (4, 5),
        (4, 7),
        (5, 3),
        (5, 8),
        (6, 8),
        (9, 1),
    ]

    grafo = Grafo(True, vertices, arestas)
    DFS(grafo, 1)
    resultado_dfs(grafo)

    # Exercício 14 da Lista:
    vertices2 = list(range(1, 14))
    arestas2 = [
        (1, 2),
        (1, 4),
        (1, 5),
        (2, 3),
        (3, 6),
        (3, 7),
        (4, 5),
        (5, 12),
        (5, 13),
        (6, 7),
        (6, 13),
        (7, 8),
        (7, 10),
        (8, 9),
        (8, 10),
        (9, 11),
        (10, 11),
        (12, 13),
    ]

    grafo2 = Grafo(False, vertices2, arestas2)
    DFS(grafo2, 7)
    resultado_dfs(grafo2)
