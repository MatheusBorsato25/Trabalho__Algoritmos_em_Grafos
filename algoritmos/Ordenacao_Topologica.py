from algoritmos.Grafo import Grafo, Tipo_Vertice, Tipo_Atributo
from algoritmos.DFS import DFS


def ordenacao_topologica(grafo: Grafo) -> list[Tipo_Vertice] | None:
    
    if not grafo.get_orientado():
        print("\nA ordenação topológica é feita apenas em grafos orientados.\n")
        return None
    
    DFS(grafo)
    
    atributos_vertices: dict[Tipo_Vertice, dict[str, Tipo_Atributo]] = grafo.get_atributos_vertices()
    
    # Armazena tuplas no formato: tempo de término -> vértice:
    tempos_termino: list[tuple[Tipo_Atributo, Tipo_Vertice]] = []
    for vertice in atributos_vertices.keys():
        tempos_termino.append((atributos_vertices[vertice]["tempo_termino"], vertice))

    # Ordena em formato decrescente pelo primeiro elemento da tupla (tempo_termino):
    tempos_termino.sort(reverse=True)

    ordem_saida: list[Tipo_Vertice] = []
    for _, vertice in tempos_termino:
        ordem_saida.append(vertice)
        
    return ordem_saida


def resultado_ordenacao_topologica(grafo: Grafo, ordem_vertices: list[Tipo_Vertice]) -> None:
    print("\nResultado da Ordenação Topológica:\n")
    
    # Mostra a ordem da ordenação topológica:
    texto_ordem = ""
    for i in range(len(ordem_vertices)):
        texto_ordem += str(ordem_vertices[i])
        if i < len(ordem_vertices) - 1:
            texto_ordem += " < "
    print(f"{texto_ordem}")
    
    # Mostra todas as arestas:
    print("\nArestas:\n")
    for u in ordem_vertices:
        for v in grafo.get_adjacentes_vertice(u):
            print(f"{u} -> {v}")
    print()
    
    
if __name__ == "__main__":
    
    # Exercício 16 da Lista:
    vertices = ["m", "n", "o", "p", "q", "r", "s", 
                "t", "u", "v", "w", "x", "y", "z"]
    arestas = [
        ("m", "q"), ("m", "r"), ("m", "x"),
        ("n", "o"), ("n", "q"), ("n", "u"),
        ("o", "r"), ("o", "s"), ("o", "v"),
        ("p", "o"), ("p", "s"), ("p", "z"),
        ("q", "t"), ("r", "u"), ("r", "y"),
        ("s", "r"), ("u", "t"), ("v", "w"),
        ("v", "x"), ("w", "z"), ("y", "v"),
    ]

    grafo = Grafo(True, vertices, arestas)
    saida: list[Tipo_Vertice] | None = ordenacao_topologica(grafo)
    if saida is not None:
        resultado_ordenacao_topologica(grafo, saida)
    
    