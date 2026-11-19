from modelagem.Cria_Grafo import cria_grafo, cria_grafo_orientado
from algoritmos.Grafo import Grafo
from algoritmos.BFS import BFS, resultado_bfs
from algoritmos.DFS import DFS, resultado_dfs
from algoritmos.Ordenacao_Topologica import ordenacao_topologica, resultado_ordenacao_topologica
from algoritmos.Kruskal import kruskal, resultado_kruskal
from algoritmos.Prim import prim, resultado_prim
from algoritmos.Dijkstra import dijkstra, resultado_dijkstra
import copy

def escolhe_vertice(grafo: Grafo, quantidade: int) -> str | tuple[str, str] | None:
    copia_vertices = grafo.get_vertices()[:]
    
    vertices_texto: list[str] = []
    print("Vértices: ")
    for vertice in copia_vertices:
        vertices_texto.append(str(vertice))
    texto_vertice: str = " | ".join(vertices_texto)
    print(texto_vertice)
    
    nome_valido: bool = False
    while not nome_valido:
        # Apenas para quantidade = 1 ou = 2:
        if quantidade == 1:
            vertice_escolhido: str = input("\nDigite o nome do vértice escolhido: ")
            if vertice_escolhido in copia_vertices:
                nome_valido = True
                return vertice_escolhido
        elif quantidade == 2:
            primeiro_vertice: str = input("\nDigite o nome do 1º vértice: ")
            segundo_vertice: str = input("\nDigite o nome do 2º vértice: ")
            if primeiro_vertice in copia_vertices and segundo_vertice in copia_vertices:
                nome_valido = True
                return (primeiro_vertice, segundo_vertice)
        
        print("Nome de vértice inválido! Digite novamente!") 
            
            
def aplica_algoritmo(grafo: Grafo, opcao: int):
    
    if opcao == 1:
        escolhido = escolhe_vertice(grafo, 1)
        BFS(grafo, escolhido)
        resultado_bfs(grafo)
    elif opcao == 2:
        escolhido = escolhe_vertice(grafo, 1)
        DFS(grafo, escolhido)
        resultado_dfs(grafo)
    elif opcao == 3:
        grafo_orientado = cria_grafo_orientado(grafo)
        saida = ordenacao_topologica(grafo_orientado)
        resultado_ordenacao_topologica(grafo_orientado, saida)
    elif opcao == 4:
        pesos_distancia = {}
        for u, v in grafo.retorna_arestas():
            pesos_distancia[(u, v)] = grafo.get_atributo_aresta(u, v, "Distancia")
        arestas_saida = kruskal(grafo, pesos_distancia)[0]
        resultado_kruskal(grafo, arestas_saida)
    elif opcao == 5:
        escolhido = escolhe_vertice(grafo, 1)
        pesos_distancia = {}
        for u, v in grafo.retorna_arestas():
            pesos_distancia[(u, v)] = grafo.get_atributo_aresta(u, v, "Distancia")
        arestas_saida = prim(grafo, pesos_distancia, escolhido)[0]
        resultado_prim(grafo, arestas_saida)
    elif opcao == 6:
        escolhido = escolhe_vertice(grafo, 1)
        pesos_distancia = {}
        for u, v in grafo.retorna_arestas():
            pesos_distancia[(u, v)] = grafo.get_atributo_aresta(u, v, "Distancia")
        arestas_saida = dijkstra(grafo, pesos_distancia, escolhido)
        resultado_dijkstra(grafo, arestas_saida, escolhido)

        
def menu(grafo: Grafo) -> None:
    
    while True:
        print("=====================================")
        print("Grafo - The Legend of Zelda: Breath of the Wild")
        print()
        print("1) Aplicar BFS")
        print("2) Aplicar DFS")
        print("3) Aplicar Ordenação Topológica")
        print("4) Aplicar Kruskal")
        print("5) Aplicar Prim")
        print("6) Aplicar Dijkstra")
        print("7) Sair")
        
        try:
            opcao: int = int(input("\nEscolha uma Opção: "))
            if opcao >= 1 and opcao <= 6:
                print()
                copia_grafo = copy.deepcopy(grafo)
                aplica_algoritmo(copia_grafo, opcao)
            elif opcao == 7:
                print("\nFim da Execução. Obrigado!\n")
                break
            else:
                print("\nOpção Inválida!\n") 
        except ValueError:
            print("\nPor favor, digite um número válido!\n")
            
if __name__ == "__main__":
    
    with open("modelagem/shrines.json", "r") as arquivo:
        grafo: Grafo = cria_grafo(arquivo)
        print(grafo.num_vertices())
        print(grafo.num_arestas())
    
    menu(grafo)
    
    