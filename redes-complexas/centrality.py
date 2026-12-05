"""Cálculo das centralidades dos nós da rede."""

import networkx as nx
import pandas as pd


def pagerank_ponderado(G: nx.Graph) -> dict:

    try:
        return nx.pagerank(G, weight="weight")
    except ImportError:
        print("[aviso] scipy ausente: PageRank calculado SEM pesos "
              "(pip install scipy para o valor ponderado).")
        return nx.pagerank(G)


def intermediacao_ponderada(G: nx.Graph) -> dict:

    G_dist = G.copy()
    nx.set_edge_attributes(
        G_dist, {(u, v): 1.0 / data["weight"] for u, v, data in G_dist.edges(data=True)},
        "distancia",
    )
    return nx.betweenness_centrality(G_dist, weight="distancia")


def centralidades(G: nx.Graph) -> pd.DataFrame:
    
    grau = dict(G.degree())
    grau_pond = dict(G.degree(weight="weight"))
    intermediacao = intermediacao_ponderada(G)
    try:
        autovetor = nx.eigenvector_centrality(G, weight="weight", max_iter=2000)
    except nx.PowerIterationFailedConvergence:
        autovetor = {n: float("nan") for n in G.nodes}
    pagerank = pagerank_ponderado(G)

    df = pd.DataFrame(
        {
            "nome": [G.nodes[n]["name"] for n in G.nodes],
            "decom": [G.nodes[n]["is_decom"] for n in G.nodes],
            "lab": [G.nodes[n]["lab"] for n in G.nodes],
            "grau": grau,
            "grau_pond": grau_pond,
            "intermediacao": intermediacao,
            "autovetor": autovetor,
            "pagerank": pagerank,
        },
        index=list(G.nodes),
    )
    return df.sort_values("pagerank", ascending=False)


def most_influential(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    cols = ["nome", "decom", "lab", "grau", "grau_pond", "intermediacao", "pagerank"]
    return df[cols].head(top_n)


def most_influential_decom(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    """Mesmas centralidades, mas restritas aos professores do DECOM."""
    cols = ["nome", "lab", "grau_pond", "intermediacao", "pagerank"]
    return df[df["decom"]][cols].head(top_n)
