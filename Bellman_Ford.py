from Grafo import Grafo, Tipo_Vertice, Tipo_Aresta, Tipo_Atributo

Infinito: float = float("inf")

def bellman_ford(grafo: Grafo, pesos: dict[Tipo_Aresta, int], vertice_inicial: Tipo_Vertice) -> tuple[list[Tipo_Aresta], bool]:
    
    # Inicializa os pesos em *grafo*:
    for aresta in pesos.keys():
        u, v = aresta
        grafo.set_atributo_aresta(u, v, "peso", pesos[aresta])
    
    for u in grafo.get_vertices():
        grafo.set_atributo_vertice(u, "distancia", Infinito)
        grafo.set_atributo_vertice(u, "pai", None)

    grafo.set_atributo_vertice(vertice_inicial, "distancia", 0)
    arestas_saida: list[Tipo_Aresta] = []
    
    for _ in range(1, grafo.num_vertices()):
        for aresta in grafo.retorna_arestas():
            u, v = aresta[0], aresta[1]
            pai_momentaneo_v: Tipo_Vertice = grafo.get_atributo_vertice(v, "pai")
            if grafo.get_atributo_vertice(v, "distancia") > (grafo.get_atributo_vertice(u, "distancia") + grafo.get_atributo_aresta(u, v, "peso")):
                grafo.set_atributo_vertice(v, "pai", u)
                grafo.set_atributo_vertice(v, "distancia", grafo.get_atributo_vertice(u, "distancia") + grafo.get_atributo_aresta(u, v, "peso"))
                # Atualização da lista de arestas que compõem os caminhos mínimos:
                if pai_momentaneo_v is not None:
                    arestas_saida.remove((pai_momentaneo_v, v))
                arestas_saida.append((u, v))
    
    # Verificação para encontrar ciclos por pesos negativos:     
    for aresta in grafo.retorna_arestas():
        u, v = aresta[0], aresta[1]
        if grafo.get_atributo_vertice(v, "distancia") > (grafo.get_atributo_vertice(u, "distancia") + grafo.get_atributo_aresta(u, v, "peso")):
            return [], False

    return arestas_saida, True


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

def resultado_bellman_ford(grafo: Grafo, arestas_saida: list[Tipo_Aresta], origem: Tipo_Vertice) -> None:
    print("\nResultado do Bellman-Ford:\n")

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
    
    # Exemplo do Slide:
    print("\nExemplo 1:\n")
    vertices = ["s", "t", "x", "y", "z"]
    
    arestas = [("t","x"), ("t","y"), ("t","z"), ("x","t"), ("y","x"),
            ("y","z"), ("z","x"), ("z","s"), ("s","t"), ("s","y")]
    
    pesos = {("t","x"): 5, ("t","y"): 8, ("t","z"): -4, ("x","t"): -2,
            ("y","x"): -3, ("y","z"): 9, ("z","x"): 7, ("z","s"): 2,
            ("s","t"): 6, ("s","y"): 7}

    grafo: Grafo = Grafo(True, vertices, arestas)
    vertice_inicial: Tipo_Vertice = "s"
    
    copia_grafo = grafo
    saida = bellman_ford(copia_grafo, pesos, vertice_inicial)
    if saida[1]:
        arestas_saida = saida[0]
        resultado_bellman_ford(copia_grafo, arestas_saida, vertice_inicial)
    
    # Exemplo com ciclo de peso negativo:
    print("\nExemplo 2:\n")
    pesos_ciclo_negativo = {("t","x"): -1, ("t","y"): 8, ("t","z"): -4, ("x","t"): -2,
                ("y","x"): -3, ("y","z"): 9, ("z","x"): 7, ("z","s"): 2,
                ("s","t"): 6, ("s","y"): 7}
    
    copia_grafo2 = grafo
    saida = bellman_ford(copia_grafo2, pesos_ciclo_negativo, vertice_inicial)
    if saida[1]:
        arestas_saida = saida[0]
        resultado_bellman_ford(copia_grafo2, arestas_saida, vertice_inicial)
    else:
        print("O grafo possui ciclos de peso negativo que impedem a execução precisa do algoritmo.\n")
    