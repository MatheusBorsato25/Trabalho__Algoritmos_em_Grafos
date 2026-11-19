# Trabalho

**Disciplina:** Algoritmos em Grafos  
**Professor:** Felippe Fernandes da Silva  


## Integrantes

| Nome | RA |
|------|----|
|Guilherme Jucoski da Silva|138642|
|João Paulo Moraes Macedo|139392|
|Matheus Henrique Borsato|138246|

## Estrutura do projeto

```
.
├── algoritmos/
├── imagens/
├── modelagem/
├── main.py
└── menu.py
```

### Pasta `algoritmos/`

| Arquivo | Descrição |
|---------|-----------|
| `Grafo.py` | Representação computacional de um grafo por lista de adjacência, com suporte a grafos orientados e não orientados e a atributos em vértices e arestas. |
| `BFS.py` | Busca em Largura (BFS). |
| `DFS.py` | Busca em Profundidade (DFS).|
| `Ordenacao_Topologica.py` | Ordenação topológica, baseada no DFS (apenas para grafos orientados). |
| `Kruskal.py` | Árvore geradora mínima pelo algoritmo de Kruskal. |
| `Prim.py` | Árvore geradora mínima pelo algoritmo de Prim. |
| `Dijkstra.py` | Caminho mínimo de origem única. |
| `Bellman_Ford.py` | Caminho mínimo de origem única com arestas de peso negativo. |
| `Floyd_Warshall.py` | Caminho mínimo de todos os pares. |

### Pasta `imagens/`

Contém as imagens utilizadas pela interface gráfica.

### Pasta `modelagem/`

| Arquivo | Descrição |
|---------|-----------|
| `Cria_Grafo.py` | Criação do grafo dos Shrines a partir do arquivo `shrines.json`. |
| `Exibe_Grafo.py` | Interface gráfica em Tkinter, que exibe o grafo sobre o mapa do jogo. |
| `shrines.json` | Lista dos Shrines e suas coordenadas reais. |

### Pasta principal

| Arquivo | Descrição |
|---------|-----------|
| `main.py` | Abre a interface gráfica em Tkinter. É a forma recomendada de executar o trabalho. |
| `menu.py` | Execução dos algoritmos diretamente pelo terminal, com os resultados apresentados em texto. |