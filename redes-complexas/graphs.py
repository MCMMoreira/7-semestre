"""Construção, filtragem e exportação dos grafos de coautoria."""

import networkx as nx

from config import ID_TO_NAME, LAB_SEM_LABORATORIO, UFOP_NAME

try:
    from pyvis.network import Network

    PYVIS_AVAILABLE = True
except ImportError:
    PYVIS_AVAILABLE = False


def is_ufop(node_data: dict, ufop_name: str = UFOP_NAME) -> bool:
    return ufop_name in node_data["institutions"]


def build_graph(
    collab_edges: dict,
    author_info: dict,
    professor_ids: dict,
    professor_lab: dict,
) -> nx.Graph:
    """Monta o grafo completo, preservando weight e weight_frac das arestas."""
    G = nx.Graph()
    decom_ids = set(professor_ids.values())

    for aid, info in author_info.items():
        is_decom = aid in decom_ids
        G.add_node(
            aid,
            name=ID_TO_NAME.get(aid) or info["name"],  # nome canônico do DECOM
            openalex_name=info["name"],
            institutions=info["institutions"],
            countries=info["countries"],
            is_decom=is_decom,
            # laboratório só existe para os professores do DECOM
            lab=(
                professor_lab.get(ID_TO_NAME.get(aid, ""), LAB_SEM_LABORATORIO)
                if is_decom
                else ""
            ),
        )

    for (a1, a2), pesos in collab_edges.items():
        G.add_edge(a1, a2, **pesos)
    return G


def build_graph_ufop_only(G: nx.Graph, ufop_name: str = UFOP_NAME) -> nx.Graph:
    """Grafo com APENAS relações onde ambos os nós têm afiliação à UFOP."""
    G_ufop = nx.Graph()
    for n, data in G.nodes(data=True):
        # Incluir apenas nós com alguma instituição e que tenham UFOP
        if data["institutions"] and is_ufop(data, ufop_name):
            G_ufop.add_node(n, **data)
    # Adicionar arestas apenas entre nós que permanecem no grafo
    for u, v, data in G.edges(data=True):
        if u in G_ufop and v in G_ufop:
            G_ufop.add_edge(u, v, **data)
    return G_ufop


def build_graph_decom_only(G: nx.Graph, professor_ids: dict) -> nx.Graph:
    """Grafo induzido APENAS pelos professores do DECOM (arestas entre eles)."""
    decom_ids = [aid for aid in professor_ids.values() if aid in G]
    return G.subgraph(decom_ids).copy()


def export_graphs(graphs: dict) -> None:
    """Exporta os grafos em formatos GEXF e HTML interativo."""

    # GEXF
    def prepare_gexf(G):
        G_exp = G.copy()
        for _, data in G_exp.nodes(data=True):
            if isinstance(data.get("institutions"), set):
                data["institutions"] = ", ".join(sorted(data["institutions"]))
            if isinstance(data.get("countries"), set):
                data["countries"] = ", ".join(sorted(data["countries"]))
        return G_exp

    nomes_gexf = []
    for label, G in graphs.items():
        fname = f"decom_rede_colaboracao_{label}.gexf"
        nx.write_gexf(prepare_gexf(G), fname)
        nomes_gexf.append(fname)
    print("Grafos GEXF exportados: " + ", ".join(nomes_gexf))

    # HTML interativo com PyVis
    if PYVIS_AVAILABLE:
        for label, G in graphs.items():
            fname = f"decom_rede_colaboracao_{label}.html"
            net = Network(
                height="750px",
                width="100%",
                bgcolor="#222222",
                font_color="white",
                notebook=False,
            )
            net.barnes_hut(gravity=-80000, central_gravity=0.3, spring_length=250)
            for n, data in G.nodes(data=True):
                is_dec = data.get("is_decom", False)
                color = "#ff6b6b" if is_dec else "#4dabf7"
                size = 25 if is_dec else 12
                title = (
                    f"{data.get('name', '')}<br>Lab: {data.get('lab', '')}"
                    f"<br>Inst: {data.get('institutions', '')}"
                    f"<br>Países: {data.get('countries', '')}"
                )
                net.add_node(
                    n,
                    label=data.get("name", ""),
                    title=title,
                    color=color,
                    size=size,
                )
            for u, v, data in G.edges(data=True):
                w = data.get("weight", 1)
                net.add_edge(u, v, value=w, title=f"Colaborações: {w}")
            # write_html (e não show) evita abrir o navegador e o bug do
            # template de notebook no pyvis 0.3.2.
            net.write_html(fname)
            print(f"Visualização interativa: {fname} (abra no navegador)")
    else:
        print("[aviso] pyvis não instalado. Rode: pip install pyvis")
