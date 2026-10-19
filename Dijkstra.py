from Grafo import Grafo, Tipo_Vertice, Tipo_Aresta, Tipo_Atributo

Infinito: float = float("inf")


def extrai_minimo(grafo: Grafo, conjunto_vertices: list[Tipo_Vertice]) -> Tipo_Vertice:
    
    chaves: list[int|float] = []
    for vertice in conjunto_vertices:
        chaves.append(grafo.get_atributo_vertice(vertice, "distancia"))
    menor_chave: int|float = min(chaves)
    
    vertice_saida: Tipo_Vertice = 0
    for vertice in conjunto_vertices:
        if grafo.get_atributo_vertice(vertice, "distancia") == menor_chave:
            conjunto_vertices.remove(vertice)
            vertice_saida = vertice
            break
    return vertice_saida
    


def dijkstra(grafo: Grafo, pesos: dict[Tipo_Aresta, int], vertice_inicial: Tipo_Vertice) -> list[Tipo_Aresta]:
    
    # Inicializa os pesos em *grafo*:
    for aresta in pesos.keys():
        u, v = aresta
        grafo.set_atributo_aresta(u, v, "peso", pesos[aresta])
    
    for u in grafo.get_vertices():
        grafo.set_atributo_vertice(u, "distancia", Infinito)
        grafo.set_atributo_vertice(u, "pai", None)

    grafo.set_atributo_vertice(vertice_inicial, "distancia", 0)
    # Cria uma cópia para não alterar o grafo original:
    conjunto_vertices: list[Tipo_Vertice] = grafo.get_vertices()[:]

    arestas_saida: list[Tipo_Aresta] = []
    while conjunto_vertices != []:
        u: Tipo_Vertice = extrai_minimo(grafo, conjunto_vertices)
        pai_u = grafo.get_atributo_vertice(u, "pai")
        if pai_u is not None:
            arestas_saida.append((pai_u, u))
        for v in grafo.get_adjacentes_vertice(u):
            if grafo.get_atributo_vertice(v, "distancia") > (grafo.get_atributo_vertice(u, "distancia") + grafo.get_atributo_aresta(u, v, "peso")):
                grafo.set_atributo_vertice(v, "pai", u)
                grafo.set_atributo_vertice(v, "distancia", grafo.get_atributo_vertice(u, "distancia") + grafo.get_atributo_aresta(u, v, "peso"))
    
    return arestas_saida


def caminho(arestas_saida: list[Tipo_Aresta], origem: Tipo_Vertice, destino: Tipo_Vertice) -> list[Tipo_Vertice]:
    # A chave é o filho e o valor é o pai:
    pais: dict[Tipo_Vertice, Tipo_Vertice] = {}
    for u, v in arestas_saida:
        pais[v] = u

    percurso: list[Tipo_Vertice] = [destino]
    atual = destino
    while atual != origem:
        if atual not in pais.keys():
            return [] # Sem caminho
        atual = pais[atual]
        percurso.append(atual)

    percurso.reverse()
    return percurso

def resultado_dijkstra(grafo: Grafo, arestas_saida: list[Tipo_Aresta], origem: Tipo_Vertice) -> None:
    print("\nResultado do Dijkstra:\n")

    print("Vértices:\n")
    for u in grafo.get_vertices():
        chave_u: Tipo_Atributo = grafo.get_atributo_vertice(u, "distancia")
        pai_u: Tipo_Atributo = grafo.get_atributo_vertice(u, "pai")
        print(f"Vértice {u} -> Distancia: {chave_u}; Pai: {pai_u}")
    
    print("\nCaminhos Mínimos:\n")
    for u in grafo.get_vertices():
        percurso = caminho(arestas_saida, origem, u) # u -> destino
        if percurso == []:
            print(f"{u} é inalcançável a partir de {origem}.")
        else:
            distancia: int|float = grafo.get_atributo_vertice(u, "distancia")
            vertices_texto: list[str] = []
            for vertice in percurso:
                vertices_texto.append(str(vertice))
            texto_caminho: str = " -> ".join(vertices_texto)
            print(f"{u}: {texto_caminho} (distância = {distancia})")
    print()

if __name__ == "__main__":
    
    # Exercício 19 da Lista:
    vertices = ["a", "b", "c", "d", "e", "f", "g", "h", "i"]
    arestas = [
        ("h", "g"), ("c", "i"), ("g", "f"), ("a", "b"), ("c", "f"), ("i", "g"),
        ("c", "d"), ("h", "i"), ("a", "h"), ("b", "c"), ("d", "e"), ("e", "f"),
        ("b", "h"), ("d", "f"),
    ]
    pesos = {
        ("h", "g"): 1, ("c", "i"): 2, ("g", "f"): 2,
        ("a", "b"): 4, ("c", "f"): 4, ("i", "g"): 6,
        ("c", "d"): 7, ("h", "i"): 7, ("a", "h"): 8,
        ("b", "c"): 8, ("d", "e"): 9, ("e", "f"): 10,
        ("b", "h"): 11, ("d", "f"): 14,
    }

    grafo = Grafo(False, vertices, arestas)
    vertice_inicial: Tipo_Vertice = "a"
    arestas_saida = dijkstra(grafo, pesos, vertice_inicial)
    resultado_dijkstra(grafo, arestas_saida, vertice_inicial)
    
    # Teste com Vértices Inalcancáveis:
    vertices = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k"]
    arestas = [
        ("k", "g"), ("c", "i"), ("g", "f"), ("a", "b"), ("c", "f"), ("i", "g"),
        ("c", "j"), ("k", "i"), ("a", "k"), ("b", "c"), ("j", "e"), ("e", "f"),
        ("b", "k"), ("j", "f"), ("d", "h"),
    ]
    pesos = {
        ("k", "g"): 1, ("c", "i"): 2, ("g", "f"): 2,
        ("a", "b"): 4, ("c", "f"): 4, ("i", "g"): 6,
        ("c", "j"): 7, ("k", "i"): 7, ("a", "k"): 8,
        ("b", "c"): 8, ("j", "e"): 9, ("e", "f"): 10,
        ("b", "k"): 11, ("j", "f"): 14, ("d", "h"): 15,
    }

    grafo = Grafo(False, vertices, arestas)
    vertice_inicial: Tipo_Vertice = "a"
    arestas_saida = dijkstra(grafo, pesos, vertice_inicial)
    resultado_dijkstra(grafo, arestas_saida, vertice_inicial)   
    
    
    