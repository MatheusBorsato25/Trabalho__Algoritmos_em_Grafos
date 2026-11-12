import tkinter as tk
from typing import Callable

from Bellman_Ford import bellman_ford, caminho_bellman_ford
from Dijkstra import dijkstra
from Grafo import Grafo, Tipo_Aresta
from Prim import prim
from Kruskal import kruskal
from BFS import BFS
from DFS import DFS
from Floyd_Warshall import floyd_warshall, caminho_floyd_warshall



def converter_coordenadas(x, z):
    x_mapa = 540 + x * 0.095
    y_mapa = 477 + z * 0.095

    return x_mapa, y_mapa

class ExibirGrafo:

    def __init__(self, grafo: Grafo) -> None:
        self.grafo = grafo

        self.root = tk.Tk()

        self.root.title("Trabalho Grafos - Zelda BOTW")
        self.root.geometry("1600x956")
    
        self.canvas = tk.Canvas(self.root, width=1600, height=956, background="#FFFFFF")
    
        self.canvas.pack()
        self.moldura = tk.PhotoImage(file="imagens/overlay-sheikah.png")
        self.fundo_azul = tk.PhotoImage(file="imagens/fundo.png")
        self.mapa = tk.PhotoImage(file="imagens/mapa.png")
        self.shrine = tk.PhotoImage(file="imagens/shrine.png")
        self.shrine_hover = tk.PhotoImage(file="imagens/shrine_hover.png")

        self.selecionando: bool = True
        self.a_serem_selecionados = 0
        self.selecionados: list[tuple[str, int]] = []

        self.ao_terminar_selecao: Callable[[list[str]], None] | None = None

        self.vertices_imagens = {}
        self.arestas_linhas: dict[Tipo_Aresta, int] = {}

    def extrair_arestas(self) -> dict[Tipo_Aresta, float]:
        arestas: dict[Tipo_Aresta, float] = {}
        

        for origem in self.grafo.get_vertices():
            for destino in self.grafo.get_adjacentes_vertice(origem):

                peso = self.grafo.get_atributo_aresta(origem, destino, "Distancia")

                assert isinstance(peso, float)

                arestas[(origem, destino)] = peso
             

        return arestas


    def extrai_coordenadas(self):

        lista = []

        for vertice in self.grafo.get_vertices():
            x = self.grafo.get_atributo_vertice(vertice, "x")
            z = self.grafo.get_atributo_vertice(vertice, "z")

            x, z = converter_coordenadas(x, z)

            lista.append(
                {
                    "nome": vertice,
                    "x": x,
                    "z": z,
                    "adj": self.grafo.get_adjacentes_vertice(vertice),
                }
            )

        return lista


    def entrar(self, event, id_imagem):
        self.canvas.itemconfig(id_imagem, image=self.shrine_hover)


    def sair(self, event, id_imagem, nome):
        if (nome, id_imagem) not in self.selecionados:
            self.canvas.itemconfig(id_imagem, image=self.shrine)


    def clica(self, event, id_imagem, nome: str):
        
        if self.selecionando and self.a_serem_selecionados != 0:
            if (nome, id_imagem) not in self.selecionados:
                self.selecionados.append((nome, id_imagem))
                self.a_serem_selecionados -= 1
                self.canvas.itemconfig(id_imagem, image=self.shrine_hover)

                if self.a_serem_selecionados == 0:
                    self.selecionando = False

                    vertices = [item[0] for item in self.selecionados]

                    callback = self.ao_terminar_selecao
                    self.ao_terminar_selecao = None

                    if callback is not None:
                        callback(vertices) 
            else:
                self.selecionados.remove((nome, id_imagem))
                self.a_serem_selecionados += 1
                self.canvas.itemconfig(id_imagem, image=self.shrine)



    def encerrar(self, event):
        self.selecionando = False
        self.a_serem_selecionados = 0
        self.ao_terminar_selecao = None

        for item in self.selecionados:
            self.canvas.itemconfig(item[1], image=self.shrine)

        self.selecionados.clear()

        self.limpar_resultado()

        self.canvas.delete('bloqueio')
        self.canvas.delete('texto_erro')


    def solicitar_vertices(self, quantidade: int, callback: Callable[[list[str]], None]):

        self.selecionados.clear()
        self.bloquear_botoes()

        self.a_serem_selecionados = quantidade
        self.ao_terminar_selecao = callback
        self.selecionando = quantidade > 0

        if quantidade == 0:
            self.ao_terminar_selecao = None
            callback([])


    def bloquear_botoes(self):

        setattr(self.canvas, "imagens_bloqueio", self.fundo_azul)

        self.canvas.create_image(1080, 0, image=self.fundo_azul, anchor="nw", tags="bloqueio")

        self.canvas.create_rectangle(1240, 400, 1440, 460, outline="#ff726b", width=3, tags=('bloqueio', 'cancelar'), fill="#ffb1ad")
        self.canvas.create_text(1340, 430, text="Cancelar", font=("Roboto", 14, "bold"), tags=('bloqueio', 'cancelar'), fill="red")

        self.canvas.tag_bind('cancelar', "<Button-1>", lambda event: self.encerrar(event))

    def limpar_resultado(self):
        for id_linha in self.arestas_linhas.values():
            self.canvas.itemconfig(
                id_linha,
                fill="white",
                width=1
            )
        self.canvas.delete('texto_resultado')

       
    def executar_bellman(self, event):

        self.solicitar_vertices(
            2,
            lambda vertices: self.mostrar_resultado_bellman(
                vertices[0],
                vertices[1],
            )
        )


    def mostrar_resultado_bellman(self, origem, destino):
        arestas = self.extrair_arestas()
        arestas, sucesso = bellman_ford(self.grafo, arestas, origem)

        if not sucesso:
            self.canvas.create_text(800, 40, text="O caminho selecionado não existe", fill='red', font=("Roboto", 16, 'bold'), tags='texto_erro')
            return

        vertices = caminho_bellman_ford(arestas, origem, destino)

        if len(vertices) == 0:
            self.canvas.create_text(800, 40, text="O caminho selecionado não existe", fill='red', font=("Roboto", 16, 'bold'), tags='texto_erro')
            return

        arestas_caminho: list[Tipo_Aresta] = list(zip(vertices, vertices[1:]))

        arestas_caminho = list(zip(vertices, vertices[1:]))

        for aresta in arestas_caminho:
            self.canvas.itemconfig(self.arestas_linhas[aresta], width=3, fill="#00FF00")
   

    def executar_dijkstra(self, event):
        self.solicitar_vertices(
            2,
            lambda vertices: self.mostrar_resultado_dijkstra(
                vertices[0],
                vertices[1]
            )
        )

    def mostrar_resultado_dijkstra(self, origem, destino: str):
        arestas = self.extrair_arestas()
        arestas = dijkstra(self.grafo, arestas, origem)

        vertice: str = destino
        while vertice != origem:
            novo_vertice = self.grafo.get_atributo_vertice(vertice, "pai")
            if novo_vertice is None:
                self.canvas.create_text(800, 40, text="O caminho selecionado não existe", fill='red', font=("Roboto", 16, 'bold'), tags='texto_erro')
                return
            novo_vertice = str(novo_vertice)
                
            self.canvas.itemconfig(self.arestas_linhas[(vertice, novo_vertice)], fill="#00FF00", width=3)
            vertice = novo_vertice

    def executar_prim(self, event):
        self.canvas.delete('texto_resultado')
        self.solicitar_vertices(1, lambda vertices: self.mostrar_resultado_prim(vertices[0]))

    def mostrar_resultado_prim(self, origem: str):

        arestas_pesos = self.extrair_arestas()
        
        arestas_mst, peso_total, qtd_vertices = prim(self.grafo, arestas_pesos, origem)

        for u, v in arestas_mst:
            if (u, v) in self.arestas_linhas:
                self.canvas.itemconfig(self.arestas_linhas[(u, v)], fill="#00FF00", width=3)
            elif (v, u) in self.arestas_linhas:
                self.canvas.itemconfig(self.arestas_linhas[(v, u)], fill="#00FF00", width=3)

        texto = f"Vértices: {qtd_vertices} | Distância Total: {peso_total}"
        self.canvas.create_text(800, 40, text=texto, fill="#00FF00", font=("Roboto", 16, "bold"), tags="texto_resultado")

    def executar_kruskal(self, event):
        self.solicitar_vertices(0, lambda _: self.mostrar_resultado_kruskal())

    def mostrar_resultado_kruskal(self):
        arestas_pesos = self.extrair_arestas()
        
        arestas_mst, peso_total, qtd_vertices = kruskal(self.grafo, arestas_pesos)

        for u, v in arestas_mst:
            if (u, v) in self.arestas_linhas:
                self.canvas.itemconfig(self.arestas_linhas[(u, v)], fill="#00FF00", width=3)
            elif (v, u) in self.arestas_linhas:
                self.canvas.itemconfig(self.arestas_linhas[(v, u)], fill="#00FF00", width=3)

        texto = f"Kruskal - Vértices: {qtd_vertices} | Distância Total: {peso_total}"
        self.canvas.create_text(800, 40, text=texto, fill="#00FF00", font=("Roboto", 16, "bold"), tags="texto_resultado")

    def executar_bfs(self, event):
        # Vertice inicial
        self.solicitar_vertices(1, lambda vertices: self.mostrar_resultado_bfs(vertices[0]))

    def mostrar_resultado_bfs(self, origem: str):

            arestas_arvore, ordem_visita = BFS(self.grafo, origem)
            arestas_pesos = self.extrair_arestas()

            distancia_total = 0 

            for u, v in arestas_arvore:
                peso = arestas_pesos.get((u, v)) or arestas_pesos.get((v, u), 0)
                distancia_total += peso

                if (u, v) in self.arestas_linhas:
                    self.canvas.itemconfig(self.arestas_linhas[(u, v)], fill="#00FF00", width=3)
                elif (v, u) in self.arestas_linhas:
                    self.canvas.itemconfig(self.arestas_linhas[(v, u)], fill="#00FF00", width=3)

            
            qtd_vertices = len(ordem_visita)

            texto_final = f"BFS - Vértices visitados: {qtd_vertices} | Distância percorrida: {distancia_total}"
            
            
            self.canvas.create_text(800, 45, text=texto_final, fill="#00FF00", font=("Roboto", 14, "bold"), justify=tk.CENTER, tags="texto_resultado")


            # Lista de descoberta     
            caminho_str = " -> ".join(map(str, ordem_visita))
            texto_lista = f"Ordem de Descoberta (BFS):\n{caminho_str}"

            self.canvas.create_rectangle(100, 840, 1500, 930, fill="#2b2b2b", outline="#00FFFF", width=2, tags='texto_resultado')
            
            self.canvas.create_text(800, 885, text=texto_lista, fill="#00FFFF", font=("Roboto", 6, "bold"), width=1350, justify=tk.CENTER, tags="texto_resultado")



    def executar_dfs(self, event):
        self.solicitar_vertices(1, lambda vertices: self.mostrar_resultado_dfs(vertices[0]))    

    def mostrar_resultado_dfs(self, origem: str):
        
        arestas_pesos = self.extrair_arestas()
        
        arestas_arvore, ordem_visita, qtd_vertices, distancia_total = DFS(self.grafo, origem, arestas_pesos)

        for u, v in arestas_arvore:
            if (u, v) in self.arestas_linhas:
                self.canvas.itemconfig(self.arestas_linhas[(u, v)], fill="#00FF00", width=3)
            elif (v, u) in self.arestas_linhas:
                self.canvas.itemconfig(self.arestas_linhas[(v, u)], fill="#00FF00", width=3)

        texto_topo = f"DFS - Vértices visitados: {qtd_vertices} | Distância percorrida: {distancia_total}"
        
        self.canvas.create_text(800, 45, text=texto_topo, fill="#00FF00", font=("Roboto", 14, "bold"),  justify=tk.CENTER, tags="texto_resultado")

        # Lista de descoberta
        caminho_str = " -> ".join(map(str, ordem_visita))
        texto_rodape = f"Ordem de Descoberta (DFS):\n{caminho_str}"

        self.canvas.create_rectangle(100, 840, 1500, 930, fill="#2b2b2b", outline="#00FFFF", width=2, tags='texto_resultado')

        self.canvas.create_text(800, 885, text=texto_rodape, fill="#00FFFF", font=("Roboto", 6, "bold"), width=1350, justify=tk.CENTER, tags="texto_resultado")


    def executar_floyd(self, event):
        
        self.solicitar_vertices(2,lambda vertices: self.mostrar_resultado_floyd(vertices[0], vertices[1]))

    def mostrar_resultado_floyd(self, origem: str, destino: str):
            
            arestas_pesos = self.extrair_arestas()
            
            
            matriz_caminhos_minimos, matriz_pais = floyd_warshall(self.grafo, arestas_pesos)

            vertices_do_grafo = self.grafo.get_vertices()
            percurso = caminho_floyd_warshall(vertices_do_grafo, matriz_pais, origem, destino)

            if not percurso:
                self.canvas.create_text(800, 40, text="O caminho selecionado não existe", fill='red', font=("Roboto", 16, 'bold'), tags='texto_erro')
                return

            i = vertices_do_grafo.index(origem)
            j = vertices_do_grafo.index(destino)
            distancia = matriz_caminhos_minimos[i][j]
           
            arestas_caminho = list(zip(percurso, percurso[1:]))
            for u, v in arestas_caminho:
                if (u, v) in self.arestas_linhas:
                    self.canvas.itemconfig(self.arestas_linhas[(u, v)], fill="#00FF00", width=3)
                elif (v, u) in self.arestas_linhas:
                    self.canvas.itemconfig(self.arestas_linhas[(v, u)], fill="#00FF00", width=3)

    
            texto_topo = f"Floyd-Warshall - Distância: {distancia:.2f}"
        
            self.canvas.create_rectangle(550, 15, 1050, 75, fill="#2b2b2b", outline="#00FF00", width=2, tags='texto_resultado')
            self.canvas.create_text(800, 45, text=texto_topo, fill="#00FF00", font=("Roboto", 14, "bold"), justify=tk.CENTER, tags="texto_resultado")

           
            caminho_str = " -> ".join(map(str, percurso))
            texto_lista = f"Caminho Mínimo (Floyd-Warshall):\n{caminho_str}"

            self.canvas.create_rectangle(100, 840, 1500, 930, fill="#2b2b2b", outline="#00FFFF", width=2, tags='texto_resultado')
            
            self.canvas.create_text(800, 885, text=texto_lista, fill="#00FFFF", font=("Roboto", 8, "bold"), width=1350, justify=tk.CENTER, tags="texto_resultado")

            # Matriz de Caminhos Mínimos
            janela_matriz = tk.Toplevel(self.root)
            janela_matriz.title("Matriz de Caminhos Mínimos - Floyd-Warshall")
            janela_matriz.geometry("1000x600")
            janela_matriz.configure(bg="#1e1e1e")

            texto_matriz = "Matriz de Caminhos Mínimos (Todos os Vértices):\n\n"
            
            cabecalho = "     " + "".join([f"{str(vertices_do_grafo[col])[:4]:>12}" for col in range(len(vertices_do_grafo))])
            texto_matriz += cabecalho + "\n"
            
            for linha in range(len(vertices_do_grafo)):
                linha_str = f"{str(vertices_do_grafo[linha])[:4]:>4} " 
                for coluna in range(len(vertices_do_grafo)):
                    valor = matriz_caminhos_minimos[linha][coluna]
                    if valor == float("inf"):
                        linha_str += f"{'INF':>12}"
                    else:
                        linha_str += f"{valor:>12.2f}"
                texto_matriz += linha_str + "\n"

            scrollbar_y = tk.Scrollbar(janela_matriz)
            scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

            scrollbar_x = tk.Scrollbar(janela_matriz, orient=tk.HORIZONTAL)
            scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)

            caixa_texto = tk.Text(
            janela_matriz, 
            bg="#1e1e1e", 
            fg="#00FFFF", 
            font=("Courier", 10, "bold"), 
            wrap=tk.NONE, 
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )
            caixa_texto.insert(tk.END, texto_matriz)
            caixa_texto.config(state=tk.DISABLED) 
            caixa_texto.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
            
            scrollbar_y.config(command=caixa_texto.yview)
            scrollbar_x.config(command=caixa_texto.xview)

    def exibe_grafo(self):
        
        # Botões
        botao_bellman = tk.PhotoImage(file="imagens/bellman.png")
        botao_bfs = tk.PhotoImage(file="imagens/bfs.png")
        botao_dfs = tk.PhotoImage(file="imagens/dfs.png")
        botao_dijkstra = tk.PhotoImage(file="imagens/dijkstra.png")
        botao_floyd = tk.PhotoImage(file="imagens/floyd.png")
        botao_kruskal = tk.PhotoImage(file="imagens/Kruskal.png")
        botao_prim = tk.PhotoImage(file="imagens/Prim.png")


        self.canvas.create_image(0, 0, image=self.mapa, anchor="nw")
        self.canvas.create_image(1080, 0, image=self.fundo_azul, anchor="nw")
        self.canvas.create_image(0, 0, image=self.moldura, anchor="nw")

        bellman = self.canvas.create_image(1100, 150, image=botao_bellman, anchor="nw")
        bfs = self.canvas.create_image(1100, 250, image=botao_bfs, anchor="nw")
        dfs = self.canvas.create_image(1100, 350, image=botao_dfs, anchor="nw")
        dijkstra = self.canvas.create_image(1100, 450, image=botao_dijkstra, anchor="nw")
        floyd = self.canvas.create_image(1100, 550, image=botao_floyd, anchor="nw")
        kruskal = self.canvas.create_image(1100, 650, image=botao_kruskal, anchor="nw")
        prim = self.canvas.create_image(1100, 750, image=botao_prim, anchor="nw")

        self.canvas.tag_bind(bellman, "<Button-1>", lambda event: self.executar_bellman(event))
        self.canvas.tag_bind(bfs, "<Button-1>", lambda event: self.executar_bfs(event))
        self.canvas.tag_bind(dfs, "<Button-1>", lambda event: self.executar_dfs(event))
        self.canvas.tag_bind(dijkstra, "<Button-1>", lambda event: self.executar_dijkstra(event))
        self.canvas.tag_bind(floyd, "<Button-1>", lambda event: self.executar_floyd(event))
        self.canvas.tag_bind(kruskal, "<Button-1>", lambda event: self.executar_kruskal(event))
        self.canvas.tag_bind(prim, "<Button-1>", lambda event: self.executar_prim(event))

        coords = self.extrai_coordenadas()

        for coordenada in coords:
            x = coordenada["x"]
            z = coordenada["z"]
            for adj in coordenada["adj"]:
                x_adj = self.grafo.get_atributo_vertice(adj, "x")
                z_adj = self.grafo.get_atributo_vertice(adj, "z")
                x_adj, z_adj = converter_coordenadas(x_adj, z_adj)

                id_linha = self.canvas.create_line(x, z, x_adj, z_adj, width=1, fill="white")

                self.arestas_linhas[(coordenada['nome'] ,adj)] = id_linha

        for coordenada in coords:
            x = coordenada["x"]
            z = coordenada["z"]
            nome = coordenada["nome"]
            id_imagem = self.canvas.create_image(x, z, image=self.shrine)

            self.vertices_imagens[nome] = id_imagem

            self.canvas.tag_bind(
                id_imagem,
                "<Enter>",
                lambda event, id=id_imagem: self.entrar(event, id),
            )

            self.canvas.tag_bind(id_imagem,"<Leave>",lambda event, id=id_imagem, nome=nome: self.sair(
                event, id, nome=nome
                ),
            )

            self.canvas.tag_bind(
                id_imagem,
                "<Button-1>",
                lambda event, id=id_imagem, nome=nome: self.clica(
                    event, id, nome=nome,
                ),
            )

        self.root.mainloop()
