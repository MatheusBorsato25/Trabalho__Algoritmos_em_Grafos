from algoritmos.Grafo import Grafo, Tipo_Vertice, Tipo_Aresta, Tipo_Atributo

Infinito: float = float("inf")

# Retorna a matriz com os valores dos caminhos mínimos e a matriz dos pais.
def floyd_warshall(grafo: Grafo, pesos: dict[Tipo_Aresta, int]) -> tuple[list[list[int|float]], list[list[int|None]]]:

    # Inicializa os pesos em *grafo*:
    for aresta in pesos.keys():
        u, v = aresta
        grafo.set_atributo_aresta(u, v, "peso", pesos[aresta])

    n: int = len(grafo.get_vertices())
    
    # Preenchimento inicial da matriz de caminhos mínimos:
    matriz_caminhos_minimos: list[list[int|float]] = []
    for i in range(n):
        matriz_caminhos_minimos.append([Infinito] * n)
        matriz_caminhos_minimos[i][i] = 0
    for u, v in grafo.retorna_arestas():
        i: int = grafo.get_vertices().index(u)
        j: int = grafo.get_vertices().index(v)
        matriz_caminhos_minimos[i][j] = grafo.get_atributo_aresta(u, v, "peso")

    # Preenchimento inicial da matriz de pais:
    matriz_pais: list[list[int|None]] = []
    for i in range(n):
        matriz_pais.append([None] * n)
        for j in range(n):
            if i == j or matriz_caminhos_minimos[i][j] == Infinito:
                matriz_pais[i][j] = None
            else:
                matriz_pais[i][j] = i

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if matriz_caminhos_minimos[i][j] > matriz_caminhos_minimos[i][k] + matriz_caminhos_minimos[k][j]:
                    matriz_caminhos_minimos[i][j] = matriz_caminhos_minimos[i][k] + matriz_caminhos_minimos[k][j]
                    matriz_pais[i][j] = matriz_pais[k][j]

    return matriz_caminhos_minimos, matriz_pais


def caminho_floyd_warshall(vertices: list[Tipo_Vertice], matriz_pais: list[list[int|None]], origem: Tipo_Vertice, destino: Tipo_Vertice) -> list[Tipo_Vertice]:
    i: int = vertices.index(origem)
    j: int = vertices.index(destino)

    if i != j and matriz_pais[i][j] is None:
        return [] # Não há caminho válido.

    percurso: list[Tipo_Vertice] = [destino]
    atual: int = j
    while atual != i:
        atual = matriz_pais[i][atual]
        percurso.append(vertices[atual])

    percurso.reverse()
    return percurso


def resultado_floyd_warshall(grafo: Grafo, matriz_caminhos_minimos: list[list[int|float]], matriz_pais: list[list[int|None]]) -> None:
    vertices: list[Tipo_Vertice] = grafo.get_vertices()

    print("\nResultado do Floyd-Warshall:")
    print("\nCaminhos Mínimos:\n")
    for u in vertices:
        for v in vertices:
            if u == v:
                continue
            percurso = caminho_floyd_warshall(vertices, matriz_pais, u, v)
            if percurso == []:
                print(f"{u} -> {v}: inalcançável.")
            else:
                vertices_texto: list[str] = []
                for vertice in percurso:
                    vertices_texto.append(str(vertice))
                texto_caminho: str = " -> ".join(vertices_texto)
                distancia = matriz_caminhos_minimos[vertices.index(u)][vertices.index(v)]
                print(f"{u} -> {v}: {texto_caminho} (distância = {distancia})")
    print()


if __name__ == "__main__":

    # Exemplo do Slide:
    vertices = [1, 2, 3, 4, 5]

    arestas = [(1, 2), (1, 3), (1, 5), (2, 4), (2, 5),
               (3, 2), (4, 1), (4, 3), (5, 4)]

    pesos = {(1, 2): 3, (1, 3): 8, (1, 5): -4, (2, 4): 1, (2, 5): 7,
             (3, 2): 4, (4, 1): 2, (4, 3): -5, (5, 4): 6}

    grafo: Grafo = Grafo(True, vertices, arestas)
    matriz_caminhos_minimos, matriz_pais = floyd_warshall(grafo, pesos)
    resultado_floyd_warshall(grafo, matriz_caminhos_minimos, matriz_pais)
    
    
    