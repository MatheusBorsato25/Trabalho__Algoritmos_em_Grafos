from enum import Enum

# Um vértice pode ser um inteiro (1, 2, ..) ou uma string ("A", "B"):
type Tipo_Vertice = str | int
# Aresta -> união de dois vértices:
type Tipo_Aresta = tuple[Tipo_Vertice, Tipo_Vertice]
# Tipos de dados possíveis para um atributo de um vértice/aresta:
type Tipo_Atributo = str | int | float | Enum

class Grafo:
    """
    Representa um grafo.
    """  
    orientado: bool
    vertices: list[Tipo_Vertice]
    lista_adjacencia: dict[Tipo_Vertice, list[Tipo_Vertice]]
    atributos_vertices: dict[Tipo_Vertice, dict[str, Tipo_Atributo]]
    atributos_arestas: dict[Tipo_Aresta, dict[str, Tipo_Atributo]]
    
    def __init__(self, orientado: bool = False, vertices: list[Tipo_Vertice] | None = None, 
                arestas: list[Tipo_Aresta] | None = None) -> None:
        
        self.orientado: bool = orientado
        self.vertices: list[Tipo_Vertice] = []
        self.lista_adjacencia: dict[Tipo_Vertice, list[Tipo_Vertice]] = {}
        self.atributos_vertices: dict[Tipo_Vertice, dict[str, Tipo_Atributo]] = {}
        self.atributos_arestas: dict[Tipo_Aresta, dict[str, Tipo_Atributo]] = {}

        if vertices is not None:
            for v in vertices:
                self.adicionar_vertice(v)
                
        if arestas is not None:
            for u, v in arestas:
                self.adicionar_aresta(u, v)


    def get_orientado(self) -> bool:
        return self.orientado

    def get_vertices(self) -> list[Tipo_Vertice]:
        return self.vertices

    def get_lista_adjacencia(self) -> dict[Tipo_Vertice, list[Tipo_Vertice]]:
        return self.lista_adjacencia

    def get_atributos_vertices(self) -> dict[Tipo_Vertice, dict[str, Tipo_Atributo]]:
        return self.atributos_vertices

    def get_atributos_arestas(self) -> dict[Tipo_Aresta, dict[str, Tipo_Atributo]]:
        return self.atributos_arestas


    def get_adjacentes_vertice(self, u: Tipo_Vertice) -> list[Tipo_Vertice]:
        if u not in self.vertices:
            print(f"Vértice {u} não existe no grafo.")
            return []
        return self.lista_adjacencia[u]


    def get_atributo_vertice(self, u: Tipo_Vertice, nome: str) -> Tipo_Atributo | None:
        if u not in self.vertices:
            print(f"Vértice {u} não existe no grafo.")
            return None
        return self.atributos_vertices.get(u).get(nome)


    def get_atributo_aresta(self, u: Tipo_Vertice, v: Tipo_Vertice, nome: str) -> Tipo_Atributo | None:
        if not self.existe_aresta(u, v):
            print(f"Aresta ({u},{v}) não existe no grafo.")
            return None
        return self.atributos_arestas.get((u, v)).get(nome)
    
    
    def adicionar_vertice(self, v: Tipo_Vertice) -> None:
        if v not in self.vertices:
            self.vertices.append(v)
            self.lista_adjacencia[v] = []


    def remover_vertice(self, v: Tipo_Vertice) -> None:
        if v in self.vertices:
            self.vertices.remove(v)
            self.lista_adjacencia.pop(v)
            self.atributos_vertices.pop(v)

        # Remove todas as arestas ligadas ao vértice que está sendo excluído.
        for u in self.vertices:
            if v in self.lista_adjacencia[u]:
                self.lista_adjacencia[u].remove(v)

        for aresta in list(self.atributos_arestas.keys()):
            if v in aresta:
                self.atributos_arestas.pop(aresta)


    def adicionar_aresta(self, u: Tipo_Vertice, v: Tipo_Vertice) -> None:
        if not self.orientado and u == v:
            print("Autoloops não são permitidos em grafos não orientados.")
            return

        self.adicionar_vertice(u)
        self.adicionar_vertice(v)

        if v in self.lista_adjacencia[u]:
            return
        else: 
            self.lista_adjacencia[u].append(v)
            if not self.orientado:
                self.lista_adjacencia[v].append(u)


    def remover_aresta(self, u: Tipo_Vertice, v: Tipo_Vertice) -> None:
        if not self.existe_aresta(u, v):
            print(f"Aresta ({u},{v}) não existe no grafo.")
            return None

        self.lista_adjacencia[u].remove(v)
        self.atributos_arestas.pop((u, v))

        if not self.orientado:
            self.lista_adjacencia[v].remove(u)
            self.atributos_arestas.pop((v, u))


    def set_atributo_vertice(self, v: Tipo_Vertice, nome: str, valor: Tipo_Atributo) -> None:
        if v not in self.vertices:
            print(f"Vértice {v} não existe no grafo.")
            return None
        
        if v not in self.atributos_vertices:
            self.atributos_vertices[v] = {} 
        self.atributos_vertices[v][nome] = valor


    def set_atributo_aresta(self, u: Tipo_Vertice, v: Tipo_Vertice, nome: str, valor: Tipo_Atributo) -> None:
        if not self.existe_aresta(u, v):
            print(f"Aresta ({u},{v}) não existe no grafo.")
            return None

        if (u, v) not in self.atributos_arestas:
            self.atributos_arestas[(u, v)] = {}
        self.atributos_arestas[(u, v)][nome] = valor

        if not self.orientado:
            if (v, u) not in self.atributos_arestas:
                self.atributos_arestas[(v, u)] = {}
            self.atributos_arestas[(v, u)][nome] = valor


    def retorna_arestas(self) -> list[Tipo_Aresta]:
        arestas: list[Tipo_Aresta] = []

        for u in self.vertices:
            for v in self.lista_adjacencia[u]:
                if self.orientado:
                    arestas.append((u, v))
                # Para grafos não-orientados:
                elif (u, v) not in arestas and (v, u) not in arestas:
                    arestas.append((u, v))
                    
        return arestas


    def num_vertices(self) -> int:
        return len(self.vertices)


    def num_arestas(self) -> int:
        total_arestas: int = 0
        
        for u in self.vertices:
            total_arestas += len(self.lista_adjacencia[u])
        
        if self.orientado:
            return total_arestas
        else:
            return total_arestas // 2


    def existe_aresta(self, u: Tipo_Vertice, v: Tipo_Vertice) -> bool:
        return u in self.lista_adjacencia and v in self.lista_adjacencia[u]


    def eh_adjacente(self, u: Tipo_Vertice, v: Tipo_Vertice) -> bool:
        return self.existe_aresta(u, v)


    def grau_saida(self, u: Tipo_Vertice) -> int:
        if u in self.vertices:
            return len(self.lista_adjacencia[u])
        return 0
    

    def grau_entrada(self, u: Tipo_Vertice) -> int:
        if not self.orientado:
            return self.grau_saida(u)
        else:
            arestas_entrada: int = 0
            for v in self.vertices:
                if u in self.lista_adjacencia[v]:
                    arestas_entrada += 1
            return arestas_entrada


    def grau_vertice(self, u: Tipo_Vertice) -> int:
        if not self.orientado:
            return self.grau_saida(u)
        return self.grau_entrada(u) + self.grau_saida(u)


    def vertices_isolados(self) -> list[Tipo_Vertice]:
        isolados: list[Tipo_Vertice] = []
        for u in self.vertices:
            if self.grau_vertice(u) == 0:
                isolados.append(u)
        return isolados
    

    def mostrar_lista_adjacencia(self) -> None:
        print("\nLista de Adjacência:\n")
        for u in self.vertices:
            print(f"{u} -> {self.lista_adjacencia[u]}")


    def _matriz_adjacencia(self) -> list[list[int]]:
        n = len(self.vertices)
        matriz = []
        for _ in range(n):
            matriz.append([0] * n)

        for i in range(n):
            u = self.vertices[i]
            for v in self.lista_adjacencia[u]:
                j = self.vertices.index(v)
                matriz[i][j] = 1

        return matriz
    

    def mostrar_matriz_adjacencia(self) -> None:
        matriz = self._matriz_adjacencia()

        print("\nMatriz de adjacências:\n")
        # Cabeçalho:
        print(" ", end="\t")
        for v in self.vertices:
            print(v, end="\t")
        print()

        # Imprime cada linha da matriz de adjacência:
        for i in range(len(self.vertices)):
            print(self.vertices[i], end="\t")
            for valor in matriz[i]:
                print(valor, end="\t")
            print()


    def mostrar_caracteristicas(self) -> None:
        print("=" * 60)
        
        if self.orientado:
            tipo = "orientado"
        else:
            tipo = "não orientado"
        print(f"Tipo: {tipo}")
        print(f"|V| = {self.num_vertices()}\n|E| = {self.num_arestas()}")
        print(f"V = {self.vertices}")
        print(f"E = {self.retorna_arestas()}")
 
        self.mostrar_lista_adjacencia()
        self.mostrar_matriz_adjacencia()
 
        print("=" * 60)

 
    def __repr__(self) -> str:
        if self.orientado:
            tipo = "orientado"
        else:
            tipo = "não orientado"
        return f"Grafo {tipo}:\nV = {self.vertices}\nE = {self.retorna_arestas()}"
    
    