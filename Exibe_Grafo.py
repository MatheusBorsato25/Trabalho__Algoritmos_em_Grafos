import tkinter as tk
from typing import Callable

from Bellman_Ford import bellman_ford
from Dijkstra import dijkstra
from Grafo import Grafo, Tipo_Aresta

SELECIONANDO: bool = True
A_SEREM_SELECIONADOS = 0
SELECIONADOS = []

AO_TERMINAR_SELECAO: Callable[[list[str]], None] | None = None

vertices_imagens = {}
arestas_linhas = {}

def converter_coordenadas(x, z):
    x_mapa = 540 + x * 0.095
    y_mapa = 477 + z * 0.095

    return x_mapa, y_mapa


def extrair_arestas(grafo: Grafo) -> dict[Tipo_Aresta, float]:
    arestas: dict[Tipo_Aresta, float] = {}
    visitadas = set()

    for origem in grafo.get_vertices():
        for destino in grafo.get_adjacentes_vertice(origem):

            if (destino, origem) in visitadas:
                continue

            peso = grafo.get_atributo_aresta(origem, destino, "Distancia")

            assert isinstance(peso, float)

            arestas[(origem, destino)] = peso
            visitadas.add((origem, destino))

    return arestas




def extrai_coordenadas(grafo: Grafo):

    lista = []

    for vertice in grafo.get_vertices():
        x = grafo.get_atributo_vertice(vertice, "x")
        z = grafo.get_atributo_vertice(vertice, "z")

        x, z = converter_coordenadas(x, z)

        lista.append(
            {
                "nome": vertice,
                "x": x,
                "z": z,
                "adj": grafo.get_adjacentes_vertice(vertice),
            }
        )

    return lista


def entrar(event, canvas, id_imagem, imagem_grande):
    canvas.itemconfig(id_imagem, image=imagem_grande)


def sair(event, canvas, id_imagem, imagem, nome):
    if (nome, id_imagem) not in SELECIONADOS:
        canvas.itemconfig(id_imagem, image=imagem)


def clica(event, canvas, id_imagem, imagem, imagem_selecionada, nome: str):
    global SELECIONANDO, A_SEREM_SELECIONADOS, AO_TERMINAR_SELECAO

    if SELECIONANDO and A_SEREM_SELECIONADOS != 0:
        if (nome, id_imagem) not in SELECIONADOS:
            SELECIONADOS.append((nome, id_imagem))
            A_SEREM_SELECIONADOS -= 1
            canvas.itemconfig(id_imagem, image=imagem_selecionada)

            if A_SEREM_SELECIONADOS == 0:
                SELECIONANDO = False

                vertices = [item[0] for item in SELECIONADOS]

                callback = AO_TERMINAR_SELECAO
                AO_TERMINAR_SELECAO = None

                for i in SELECIONADOS:
                    canvas.itemconfig(i[1], image=imagem)
                SELECIONADOS.clear()

                if callback is not None:
                    callback(vertices)
        else:
            SELECIONADOS.remove((nome, id_imagem))
            A_SEREM_SELECIONADOS += 1
            canvas.itemconfig(id_imagem, image=imagem)

def encerrar(event, canvas, fundo, rect, text):
    global SELECIONANDO
    global A_SEREM_SELECIONADOS

    SELECIONANDO = False
    A_SEREM_SELECIONADOS = 0
    SELECIONADOS.clear()

    canvas.delete(fundo)

    canvas.delete(rect)
    canvas.delete(text)


def solicitar_vertices( quantidade: int, callback: Callable[[list[str]], None]):
    global SELECIONANDO, A_SEREM_SELECIONADOS, AO_TERMINAR_SELECAO

    SELECIONADOS.clear()

    A_SEREM_SELECIONADOS = quantidade
    AO_TERMINAR_SELECAO = callback
    SELECIONANDO = quantidade > 0

    if quantidade == 0:
        AO_TERMINAR_SELECAO = None
        callback([])




def bloquear_botoes(canvas: tk.Canvas):

    fundo_azul = tk.PhotoImage(file="imagens/fundo.png")


    setattr(canvas, "imagens_bloqueio", fundo_azul)

    fundo = canvas.create_image(1080, 0, image=fundo_azul, anchor="nw")

    rect = canvas.create_rectangle(1240, 400, 1440, 460, outline="#ff726b", width=3, tags='cancelar', fill="#ffb1ad")
    text = canvas.create_text(1340, 430, text="Cancelar", font=("Roboto", 14, "bold"), tags='cancelar', fill="red")

    canvas.tag_bind('cancelar', "<Button-1>", lambda event: encerrar(event, canvas, fundo, rect, text))



def executar_bellman(canvas, event, grafo: Grafo):


    solicitar_vertices(
        1,
        lambda vertices: mostrar_resultado_bellman(
            canvas,
            grafo,
            vertices[0],
        )
    )

def mostrar_resultado_bellman(canvas, grafo: Grafo, origem):

    pass
    # pesos = {}

    # arestas = grafo.get_are

    # vertices = bellman_ford()

def executar_dijkstra(canvas, event, grafo: Grafo):

    solicitar_vertices(
        2,
        lambda vertices: mostrar_resultado_dijkstra(
            canvas,
            grafo,
            vertices[0],
            vertices[1]
        )
    )

def mostrar_resultado_dijkstra(canvas, grafo: Grafo, origem, destino):
    arestas = extrair_arestas(grafo)
    arestas = dijkstra(grafo, arestas, origem)





def exibe_grafo(grafo: Grafo):
    root = tk.Tk()

    root.title("Trabalho Grafos - Zelda BOTW")
    root.geometry("1600x956")

    canvas = tk.Canvas(root, width=1600, height=956, background="#FFFFFF")

    canvas.pack()

    moldura = tk.PhotoImage(file="imagens/overlay-sheikah.png")
    fundo_azul = tk.PhotoImage(file="imagens/fundo.png")
    mapa = tk.PhotoImage(file="imagens/mapa.png")
    shrine = tk.PhotoImage(file="imagens/shrine.png")
    shrine_hover = tk.PhotoImage(file="imagens/shrine_hover.png")

    # Botões
    botao_bellman = tk.PhotoImage(file="imagens/bellman.png")
    botao_bfs = tk.PhotoImage(file="imagens/bfs.png")
    botao_dfs = tk.PhotoImage(file="imagens/dfs.png")
    botao_dijkstra = tk.PhotoImage(file="imagens/dijkstra.png")
    botao_floyd = tk.PhotoImage(file="imagens/floyd.png")
    botao_kruskal = tk.PhotoImage(file="imagens/Kruskal.png")
    botao_prim = tk.PhotoImage(file="imagens/Prim.png")


    canvas.create_image(0, 0, image=mapa, anchor="nw")
    canvas.create_image(1080, 0, image=fundo_azul, anchor="nw")
    canvas.create_image(0, 0, image=moldura, anchor="nw")

    bellman = canvas.create_image(1100, 150, image=botao_bellman, anchor="nw")
    bfs = canvas.create_image(1100, 250, image=botao_bfs, anchor="nw")
    dfs = canvas.create_image(1100, 350, image=botao_dfs, anchor="nw")
    dijkstra = canvas.create_image(1100, 450, image=botao_dijkstra, anchor="nw")
    floyd = canvas.create_image(1100, 550, image=botao_floyd, anchor="nw")
    kruskal = canvas.create_image(1100, 650, image=botao_kruskal, anchor="nw")
    prim = canvas.create_image(1100, 750, image=botao_prim, anchor="nw")

    canvas.tag_bind(bellman, "<Button-1>", lambda event: executar_bellman(canvas, event, grafo))
    canvas.tag_bind(bfs, "<Button-1>", lambda event: executar_bellman(canvas, event, grafo))
    canvas.tag_bind(dfs, "<Button-1>", lambda event: executar_bellman(canvas, event, grafo))
    canvas.tag_bind(dijkstra, "<Button-1>", lambda event: executar_bellman(canvas, event, grafo))
    canvas.tag_bind(floyd, "<Button-1>", lambda event: executar_bellman(canvas, event, grafo))
    canvas.tag_bind(kruskal, "<Button-1>", lambda event: executar_bellman(canvas, event, grafo))
    canvas.tag_bind(prim, "<Button-1>", lambda event: executar_bellman(canvas, event, grafo))


    coords = extrai_coordenadas(grafo)

    for coordenada in coords:
        x = coordenada["x"]
        z = coordenada["z"]
        for adj in coordenada["adj"]:
            x_adj = grafo.get_atributo_vertice(adj, "x")
            z_adj = grafo.get_atributo_vertice(adj, "z")
            x_adj, z_adj = converter_coordenadas(x_adj, z_adj)

            id_linha = canvas.create_line(x, z, x_adj, z_adj, width=1, fill="white")

            arestas_linhas[(coordenada['nome'] ,adj)] = id_linha

    for coordenada in coords:
        x = coordenada["x"]
        z = coordenada["z"]
        nome = coordenada["nome"]
        id_imagem = canvas.create_image(x, z, image=shrine)

        vertices_imagens[nome] = id_imagem

        canvas.tag_bind(
            id_imagem,
            "<Enter>",
            lambda event, id=id_imagem: entrar(
                event, canvas, id, imagem_grande=shrine_hover
            ),
        )
        canvas.tag_bind(
            id_imagem,
            "<Leave>",
            lambda event, id=id_imagem, nome=nome: sair(
                event, canvas, id, imagem=shrine, nome=nome
            ),
        )
        canvas.tag_bind(
            id_imagem,
            "<Button-1>",
            lambda event, id=id_imagem, nome=nome: clica(
                event,
                canvas,
                id,
                imagem=shrine,
                imagem_selecionada=shrine_hover,
                nome=nome,
            ),
        )

    root.mainloop()
