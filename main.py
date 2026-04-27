import networkx as nx


g = nx.DiGraph()
g.add_edge(1, 2)       # aggiunge un edge
g.add_edge("a", "b")    # aggiunge altro edge

g.add_nodes_from([6, 7, 8, "c", "d"])                # si aspetta una lista     ----- aggiunge nodi
g.add_edges_from([(7, "c"), ("d", 8), (1, 7)])       # si aspetta una lista di tuple   --- aggiunge edges
g.add_weighted_edges_from([(7, "c", 5.0), ("d", 8, 1.0), (1, 7, 2.0)])       # aggiunge edges pesati

print(g.nodes())
print(g.edges())
print(g.get_edge_data(7, "c"))