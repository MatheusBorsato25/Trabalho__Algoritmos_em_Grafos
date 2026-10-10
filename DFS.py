from enum import Enum, auto
from Grafo import Grafo, Tipo_Vertice

# Variável global:
tempo: int = 0

# Cores possíveis dos vértices:
class Cor(Enum):
    BRANCO = auto()
    CINZA = auto()
    PRETO = auto()


def DFS(grafo: Grafo) -> None:

    for u in grafo.get_vertices():
        grafo.set_atributo_vertice(u, "cor", Cor.BRANCO)
        grafo.set_atributo_vertice(u, "pai", None)
        
    for u in grafo.get_vertices():
        if grafo.get_atributo_vertice(u, "cor") == Cor.BRANCO:
            dfs_visit(grafo, u)


def dfs_visit(grafo: Grafo, u: Tipo_Vertice) -> None:
    
    global tempo
    tempo += 1
    grafo.set_atributo_vertice(u, "cor", Cor.CINZA)
    grafo.set_atributo_vertice(u, "tempo_descoberta", tempo)
    
    for v in grafo.get_adjacentes_vertice(u):
        if grafo.get_atributo_vertice(v, "cor") == Cor.BRANCO:
            grafo.set_atributo_vertice(v, "pai", u)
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
        (1, 2), (2, 3), (2, 4), (3, 2), (4, 5), (4, 7),
        (5, 3), (5, 8), (6, 8), (9, 1),
    ]

    grafo = Grafo(True, vertices, arestas)

    DFS(grafo)
    resultado_dfs(grafo)
    
    