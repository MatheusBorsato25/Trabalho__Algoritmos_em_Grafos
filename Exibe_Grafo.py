import tkinter as tk

from Grafo import Grafo


def exibe_grafo(grafo: Grafo):
    root = tk.Tk()

    root.title("Trabalho Grafos - Zelda BOTW")
    root.geometry("1600x956")

    canvas = tk.Canvas(root, width=1600, height=956, background="#FFFFFF")

    canvas.pack()

    moldura = tk.PhotoImage(file="imagens/overlay-sheikah.png")
    fundo_azul = tk.PhotoImage(file="imagens/fundo.png")
    mapa = tk.PhotoImage(file="imagens/mapa.png")

    canvas.create_image(0, 0, image=mapa, anchor="nw")
    canvas.create_image(1080, 0, image=fundo_azul, anchor="nw")
    canvas.create_image(0, 0, image=moldura, anchor="nw")

    root.mainloop()
