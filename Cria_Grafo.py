import json
import math
from typing import TextIO, TypedDict

from Grafo import Grafo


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

    grafo = Grafo(orientado=True)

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

    vertices.sort()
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
                grafo.adicionar_aresta(v, u)

                grafo.set_atributo_aresta(u, v, "Distancia", distancia)
                grafo.set_atributo_aresta(v, u, "Distancia", distancia)

    return grafo
