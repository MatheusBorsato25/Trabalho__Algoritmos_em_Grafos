from algoritmos.Grafo import Grafo, Tipo_Vertice, Tipo_Aresta, Tipo_Atributo

Infinito: float = float("inf")


def extrai_minimo(grafo: Grafo, conjunto_vertices: list[Tipo_Vertice]) -> Tipo_Vertice:
    
    chaves: list[int|float] = []
    for vertice in conjunto_vertices:
        chaves.append(grafo.get_atributo_vertice(vertice, "chave"))
    menor_chave: int|float = min(chaves)
    
    vertice_saida: Tipo_Vertice = 0
    for vertice in conjunto_vertices:
        if grafo.get_atributo_vertice(vertice, "chave") == menor_chave:
            conjunto_vertices.remove(vertice)
            vertice_saida = vertice
            break
    return vertice_saida
    


def prim(grafo: Grafo, pesos: dict[Tipo_Aresta, int], vertice_inicial: Tipo_Vertice) -> tuple[list[Tipo_Aresta], float, int]:
    
    # Inicializa os pesos em *grafo*:
    for aresta in pesos.keys():
        u, v = aresta
        grafo.set_atributo_aresta(u, v, "peso", pesos[aresta])
    
    for u in grafo.get_vertices():
        grafo.set_atributo_vertice(u, "chave", Infinito)
        grafo.set_atributo_vertice(u, "pai", None)



    grafo.set_atributo_vertice(vertice_inicial, "chave", 0)
    # Cria uma cópia para não alterar o grafo original:
    conjunto_vertices: list[Tipo_Vertice] = grafo.get_vertices()[:]

    arestas_saida: list[Tipo_Aresta] = []
    while conjunto_vertices != []:
        u: Tipo_Vertice = extrai_minimo(grafo, conjunto_vertices)
        pai_u = grafo.get_atributo_vertice(u, "pai")
        if pai_u is not None:
            arestas_saida.append((pai_u, u))
        for v in grafo.get_adjacentes_vertice(u):
            if v in conjunto_vertices and grafo.get_atributo_aresta(u, v, "peso") < grafo.get_atributo_vertice(v, "chave"):
                grafo.set_atributo_vertice(v, "pai", u)
                grafo.set_atributo_vertice(v, "chave", grafo.get_atributo_aresta(u, v, "peso"))

    peso_total = 0
    vertices_visitados = set([vertice_inicial])

    for pai, filho in arestas_saida:
        peso_total += grafo.get_atributo_aresta(pai, filho, "peso")
        vertices_visitados.add(pai)
        vertices_visitados.add(filho)
    
    return arestas_saida, peso_total, len(vertices_visitados)
    

def resultado_prim(grafo: Grafo, arestas_saida: list[Tipo_Aresta]) -> None:
    print("\nResultado do Prim:\n")

    print("Vértices:\n")
    for u in grafo.get_vertices():
        chave_u: Tipo_Atributo = grafo.get_atributo_vertice(u, "chave")
        pai_u: Tipo_Atributo = grafo.get_atributo_vertice(u, "pai")
        print(f"Vértice {u} -> Chave: {chave_u}; Pai: {pai_u}")
    print()
    
    peso_total: int = 0
    for u, v in arestas_saida:
        peso: Tipo_Atributo = grafo.get_atributo_aresta(u, v, "peso")
        print(f"({u}, {v}) -> peso = {peso}")
        peso_total += peso

    print(f"\nPeso total = {peso_total}\n")
    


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
    arestas_saida = prim(grafo, pesos, "a")[0]
    resultado_prim(grafo, arestas_saida)
    
    