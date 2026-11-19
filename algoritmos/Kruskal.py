from algoritmos.Grafo import Grafo, Tipo_Vertice, Tipo_Aresta, Tipo_Atributo


class Conjuntos_Kruskal:
    
    conjuntos: dict[Tipo_Vertice, set[Tipo_Vertice]]
    
    def __init__(self) -> None:
        self.conjuntos = {}
    
    def make_set(self, u: Tipo_Vertice) -> None:
        novo_conjunto = set()
        novo_conjunto.add(u)
        self.conjuntos[u] = novo_conjunto
        
    def find_set(self, u: Tipo_Vertice) -> set[Tipo_Vertice]:
        return self.conjuntos[u]
    
    def union(self, u: Tipo_Vertice, v: Tipo_Vertice) -> None:
        conjunto_u = self.find_set(u)
        conjunto_v = self.find_set(v)
        
        # Faz a união direta:
        conjunto_u.update(conjunto_v)
        
        # Muda a referência dos vértices no conjunto V:
        for vertice in conjunto_v:
            self.conjuntos[vertice] = conjunto_u



def kruskal(grafo: Grafo, pesos: dict[Tipo_Aresta, int]) -> tuple[list[Tipo_Aresta], float, int]:
    
    conjuntos_kruskal: Conjuntos_Kruskal = Conjuntos_Kruskal()
    
    # Inicializa os pesos em *grafo*:
    for aresta in pesos.keys():
        u, v = aresta
        grafo.set_atributo_aresta(u, v, "peso", pesos[aresta])
    
    arestas_saida: list[Tipo_Aresta] = []
    for u in grafo.get_vertices():
        conjuntos_kruskal.make_set(u)
    
    pesos_arestas: list[tuple[Tipo_Atributo, Tipo_Aresta]] = []
    for u, v in grafo.retorna_arestas():
        peso = grafo.get_atributo_aresta(u, v, "peso")
        pesos_arestas.append((peso, (u, v)))
    # Ordena em formato crescente pelo primeiro elemento da tupla (pesos das arestas):
    pesos_arestas.sort() 

    peso_total = 0
    vertices_visitados = set()

    for aresta in pesos_arestas:
        u, v = aresta[1]
        if conjuntos_kruskal.find_set(u) is not conjuntos_kruskal.find_set(v):
            arestas_saida.append((u, v))
            conjuntos_kruskal.union(u, v)

            peso_total += aresta[0]
            vertices_visitados.add(u)
            vertices_visitados.add(v)
    
    return arestas_saida, peso_total, len(vertices_visitados)


def resultado_kruskal(grafo: Grafo, arestas_saida: list[Tipo_Aresta]) -> None:
    print("\nResultado do Kruskal:\n")

    peso_total: int = 0
    for u, v in arestas_saida:
        peso: Tipo_Atributo = grafo.get_atributo_aresta(u, v, "peso")
        print(f"({u}, {v}) -> peso = {peso}")
        peso_total += peso

    print(f"\nPeso total = {peso_total}\n")
    


if __name__ == "__main__":
    
    # Exercício 18 da Lista:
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
    arestas_saida = kruskal(grafo, pesos)[0]
    resultado_kruskal(grafo, arestas_saida)
    
    