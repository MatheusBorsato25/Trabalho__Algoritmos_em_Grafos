import json
import math
import random
from typing import TextIO, TypedDict

from algoritmos.Grafo import Grafo


class Vertice(TypedDict):
    x: float
    y: float
    z: float


def calcular_distancia(
    x1: float, y1: float, z1: float, x2: float, y2: float, z2: float
) -> float:
    """
    Calcula a distância entre os vertices v1 e v2
    """
    dx = x2 - x1
    dy = y2 - y1
    dz = z2 - z1

    distancia_xy = math.sqrt(dx**2 + dy**2)
    return math.sqrt(distancia_xy**2 + dz**2)


def cria_grafo(arquivo: TextIO) -> Grafo:
    """
    Transforma o arquivo em um grafo.

    *arquivo* deve ser um arquivo json e estar estruturado como

    [
        {
            id: str,
            name: str,
            x: float,
            y: float,
            z: float
        },
    ]

    """

    lista_shrines: list[dict[str, str | float]] = json.load(arquivo)

    grafo = Grafo(orientado=False)

    for shrine in lista_shrines:
        nome = shrine["name"]
        assert isinstance(nome, str)
        grafo.adicionar_vertice(nome)
        x = shrine["x"]
        y = shrine["y"]
        z = shrine["z"]
        grafo.set_atributo_vertice(nome, "x", x)
        grafo.set_atributo_vertice(nome, "y", y)
        grafo.set_atributo_vertice(nome, "z", z)

    vertices = grafo.get_vertices()

    for i in range(len(vertices)):
        x1 = grafo.get_atributo_vertice(vertices[i], "x")
        y1 = grafo.get_atributo_vertice(vertices[i], "y")
        z1 = grafo.get_atributo_vertice(vertices[i], "z")

        assert isinstance(x1, (int, float))
        assert isinstance(y1, (int, float))
        assert isinstance(z1, (int, float))

        for j in range(i + 1, len(vertices)):
            x2 = grafo.get_atributo_vertice(vertices[j], "x")
            y2 = grafo.get_atributo_vertice(vertices[j], "y")
            z2 = grafo.get_atributo_vertice(vertices[j], "z")

            assert isinstance(x2, (int, float))
            assert isinstance(y2, (int, float))
            assert isinstance(z2, (int, float))

            distancia = calcular_distancia(x1, y1, z1, x2, y2, z2)
            if distancia < 1000:
                u = vertices[i]
                v = vertices[j]

                grafo.adicionar_aresta(u, v)
                grafo.set_atributo_aresta(u, v, "Distancia", distancia)

    return grafo


def cria_grafo_orientado(grafo: Grafo) -> Grafo:
    """
    Transforma *grafo* em uma grafo orientado,
    seguindo uma regra de orientação com base
    em aleatoriedade.
    """
    
    vertices = grafo.get_vertices()
    ordem = vertices.copy()
    # Embaralha sempre do mesmo jeito:
    random.Random(42).shuffle(ordem)

    posicao = {}
    for i in range(len(ordem)):
        posicao[ordem[i]] = i

    grafo_orientado = Grafo(orientado=True)
    
    for v in vertices:
        grafo_orientado.adicionar_vertice(v)
        grafo_orientado.set_atributo_vertice(v, "x", grafo.get_atributo_vertice(v, "x"))
        grafo_orientado.set_atributo_vertice(v, "y", grafo.get_atributo_vertice(v, "y"))
        grafo_orientado.set_atributo_vertice(v, "z", grafo.get_atributo_vertice(v, "z"))

    for u, v in grafo.retorna_arestas():
        # Sempre orienta pela lista de posição dos vértices gerada aleatoriamente:
        if posicao[u] > posicao[v]:
            u, v = v, u
        grafo_orientado.adicionar_aresta(u, v)
        grafo_orientado.set_atributo_aresta(u, v, "Distancia", grafo.get_atributo_aresta(u, v, "Distancia"))

    return grafo_orientado

