import tkinter as tk

from Grafo import Grafo

SELECIONANDO: bool = True

SELECIONADOS = []


def converter_coordenadas(x, z):
    x_mapa = 540 + x * 0.095
    y_mapa = 477 + z * 0.095

    return x_mapa, y_mapa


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


def seleciona(event, canvas, id_imagem, imagem, imagem_selecionada, nome: str):
    global SELECIONANDO
    if SELECIONANDO:
        if nome not in SELECIONADOS:
            SELECIONADOS.append((nome, id_imagem))
            canvas.itemconfig(id_imagem, image=imagem_selecionada)
            if len(SELECIONADOS) == 2:
                SELECIONANDO = False
                for i in SELECIONADOS:
                    canvas.itemconfig(i[1], image=imagem)
                SELECIONADOS.clear()

        else:
            SELECIONADOS.remove(nome)
            canvas.itemconfig(id_imagem, image=imagem)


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
    botao_prim = tk.PhotoImage(file="imagens/Prim.png")

    canvas.create_image(0, 0, image=mapa, anchor="nw")
    canvas.create_image(1080, 0, image=fundo_azul, anchor="nw")
    canvas.create_image(0, 0, image=moldura, anchor="nw")

    canvas.create_image(1100, 200, image=botao_prim, anchor="nw")

    coords = extrai_coordenadas(grafo)

    for coordenada in coords:
        x = coordenada["x"]
        z = coordenada["z"]
        for adj in coordenada["adj"]:
            x_adj = grafo.get_atributo_vertice(adj, "x")
            z_adj = grafo.get_atributo_vertice(adj, "z")
            x_adj, z_adj = converter_coordenadas(x_adj, z_adj)

            canvas.create_line(x, z, x_adj, z_adj, width=1, fill="white")

    for coordenada in coords:
        x = coordenada["x"]
        z = coordenada["z"]
        nome = coordenada["nome"]
        id_imagem = canvas.create_image(x, z, image=shrine)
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
            lambda event, id=id_imagem, nome=nome: seleciona(
                event,
                canvas,
                id,
                imagem=shrine,
                imagem_selecionada=shrine_hover,
                nome=nome,
            ),
        )

    root.mainloop()
