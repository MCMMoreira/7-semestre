"""Detecção, estabilidade e validação de comunidades com o algoritmo de Leiden."""

from collections import defaultdict
from itertools import combinations
from statistics import mean, median, pstdev
from warnings import catch_warnings, simplefilter

import igraph as ig
import leidenalg
import networkx as nx
import pandas as pd
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

from config import LAB_SEM_LABORATORIO

# Resoluções comparadas na análise de sensibilidade (critério interno).
RESOLUCOES_TESTADAS = (0.5, 0.75, 1.0, 1.5, 2.0)

# Sementes 0..N_SEMENTES-1, reproduzíveis em todas as execuções.
N_SEMENTES = 50

# Diferença mínima de pontuação para trocar a resolução padrão 1.0.
MARGEM_SELECAO_RESOLUCAO = 0.05


def _para_igraph(G: nx.Graph, weight_attr: str = "weight_frac") -> tuple[ig.Graph, list]:
    """Converte um grafo NetworkX em igraph preservando pesos e ordem dos nós."""
    nodes = list(G.nodes)
    index = {node: i for i, node in enumerate(nodes)}
    edges, weights = [], []
    for u, v, data in G.edges(data=True):
        edges.append((index[u], index[v]))
        weights.append(float(data.get(weight_attr, data.get("weight", 1.0))))
    graph = ig.Graph(n=len(nodes), edges=edges, directed=False)
    graph.es["weight"] = weights
    return graph, nodes


def ari_entre_rotulos(rotulos_a: list, rotulos_b: list) -> float:
    """ARI do sklearn entre dois vetores de rótulos, sem avisos de classe contínua."""
    with catch_warnings():
        simplefilter("ignore", UserWarning)
        return float(adjusted_rand_score(rotulos_a, rotulos_b))


def _estabilidade_entre_sementes(particoes: list[list[int]]) -> float:
    """Média do ARI (sklearn) entre todos os pares de partições das sementes."""
    if len(particoes) < 2:
        return 0.0
    return mean(ari_entre_rotulos(a, b) for a, b in combinations(particoes, 2))


def _estabilidade_vazia(resolution: float, n_runs: int, weight_attr: str) -> dict:
    """Dicionário de estabilidade para grafos vazios ou com um único nó."""
    return {
        "resolucao": resolution,
        "n_sementes": n_runs,
        "peso": weight_attr,
        "melhor_semente": 0,
        "modularidade_media": 0.0,
        "modularidade_desvio": 0.0,
        "qualidade": 0.0,
        "comunidades_min": 0,
        "comunidades_mediana": 0,
        "comunidades_max": 0,
        "maior_comunidade": 0,
        "comunidades_unitarias": 0,
        "ari_medio": 0.0,
        "folhas_podadas": 0,
    }


def detect_communities(G: nx.Graph, resolution: float = 1.0, n_runs: int = N_SEMENTES,
                       weight_attr: str = "weight_frac") -> tuple[dict, float, dict]:

    n_runs = max(1, int(n_runs))
    est = _estabilidade_vazia(resolution, n_runs, weight_attr)

    if G.number_of_nodes() == 0:
        return {}, 0.0, est
    if G.number_of_nodes() == 1:
        node = next(iter(G.nodes))
        nx.set_node_attributes(G, {node: 0}, "community")
        est.update({
            "comunidades_min": 1, "comunidades_mediana": 1, "comunidades_max": 1,
            "maior_comunidade": 1, "comunidades_unitarias": 1,
        })
        return {0: [node]}, 0.0, est

    igraph_graph, nodes = _para_igraph(G, weight_attr)
    melhor = None
    modularidades = []
    tamanhos_particoes = []
    associacoes = []
    for seed in range(n_runs):
        particao = leidenalg.find_partition(
            igraph_graph,
            leidenalg.RBConfigurationVertexPartition,
            weights="weight",
            resolution_parameter=resolution,
            n_iterations=-1,
            seed=seed,
        )
        qualidade = float(particao.quality())
        modularidades.append(float(particao.modularity))
        tamanhos_particoes.append(len(particao))
        associacoes.append(list(particao.membership))
        if melhor is None or qualidade > melhor[0]:
            melhor = (qualidade, list(particao.membership), seed)

    _, membership, melhor_semente = melhor
    communities = defaultdict(list)
    for node, comm_id in zip(nodes, membership):
        communities[int(comm_id)].append(node)
    comunidades = dict(communities)

    nx.set_node_attributes(
        G, {node: int(cid) for cid, group in comunidades.items() for node in group}, "community"
    )

    tamanhos = [len(group) for group in comunidades.values()]
    est.update({
        "melhor_semente": melhor_semente,
        "modularidade_media": mean(modularidades),
        "modularidade_desvio": pstdev(modularidades),
        "qualidade": float(melhor[0]),
        "comunidades_min": min(tamanhos_particoes),
        "comunidades_mediana": median(tamanhos_particoes),
        "comunidades_max": max(tamanhos_particoes),
        "maior_comunidade": max(tamanhos),
        "comunidades_unitarias": sum(1 for t in tamanhos if t == 1),
        "ari_medio": _estabilidade_entre_sementes(associacoes),
    })
    return comunidades, modularidades[melhor_semente], est


def detect_communities_podado(G: nx.Graph, resolution: float = 1.0,
                              n_runs: int = N_SEMENTES,
                              weight_attr: str = "weight_frac") -> tuple[dict, float, dict]:
    folhas = {
        n for n, data in G.nodes(data=True)
        if not data.get("is_decom", False) and G.degree(n) == 1
    }
    if not folhas:
        return detect_communities(G, resolution, n_runs, weight_attr)

    G_podado = G.copy()
    G_podado.remove_nodes_from(folhas)
    comunidades_pod, modularidade, est = detect_communities(
        G_podado, resolution, n_runs, weight_attr
    )

    proximo_id = max((int(c) for c in comunidades_pod), default=-1) + 1
    comunidade_da_folha = {}
    for folha in sorted(folhas):
        atual = folha
        caminho = []
        percurso = set()
        while (atual in folhas and atual not in comunidade_da_folha
               and atual not in percurso):
            caminho.append(atual)
            percurso.add(atual)
            vizinhos = list(G.neighbors(atual))
            if not vizinhos:
                break
            atual = vizinhos[0]
        if atual in comunidade_da_folha:
            cid = comunidade_da_folha[atual]
        elif atual in G_podado:
            cid = int(G_podado.nodes[atual]["community"])
        else:
            cid = proximo_id
            proximo_id += 1
        for node in caminho:
            comunidade_da_folha[node] = cid

    comunidades = defaultdict(list)
    for node in G.nodes:
        if node in folhas:
            cid = comunidade_da_folha[node]
        else:
            cid = int(G_podado.nodes[node]["community"])
        comunidades[cid].append(node)
    comunidades = dict(comunidades)

    nx.set_node_attributes(
        G, {node: int(cid) for cid, group in comunidades.items() for node in group}, "community"
    )

    tamanhos = [len(group) for group in comunidades.values()]
    est["folhas_podadas"] = len(folhas)
    est["maior_comunidade"] = max(tamanhos)
    est["comunidades_unitarias"] = sum(1 for t in tamanhos if t == 1)
    return comunidades, modularidade, est


def validar_contra_laboratorios(G: nx.Graph, comunidades: dict) -> dict:
    """
    Compara comunidades e laboratórios na rede apenas_decom.

    Só entram docentes com laboratório conhecido (diferente de
    `LAB_SEM_LABORATORIO`). Devolve ARI, NMI e o nº de docentes considerados.
    """
    mapa_comunidade = {n: cid for cid, group in comunidades.items() for n in group}
    elegiveis = [
        n for n, data in G.nodes(data=True)
        if data.get("is_decom", False)
        and data.get("lab")
        and data["lab"] != LAB_SEM_LABORATORIO
        and n in mapa_comunidade
    ]
    if len(elegiveis) < 2:
        return {"ari": 0.0, "nmi": 0.0, "n_docentes": len(elegiveis),
                "n_comunidades": 0, "n_laboratorios": 0}

    labels_comunidade = [str(mapa_comunidade[n]) for n in elegiveis]
    labels_lab = [G.nodes[n]["lab"] for n in elegiveis]
    with catch_warnings():
        simplefilter("ignore", UserWarning)
        ari = float(adjusted_rand_score(labels_lab, labels_comunidade))
        nmi = float(normalized_mutual_info_score(labels_lab, labels_comunidade))
    return {
        "ari": ari,
        "nmi": nmi,
        "n_docentes": len(elegiveis),
        "n_comunidades": len(set(labels_comunidade)),
        "n_laboratorios": len(set(labels_lab)),
    }


def tabela_resolucoes(G: nx.Graph, weight_attr: str = "weight_frac",
                      resolucoes: tuple = RESOLUCOES_TESTADAS,
                      n_runs: int = N_SEMENTES, poda: bool = False,
                      validar_labs: bool = False) -> pd.DataFrame:
    """Compara resoluções com várias sementes; opcionalmente valida contra labs."""
    rows = []
    for resolucao in resolucoes:
        if poda:
            comunidades, modularidade, est = detect_communities_podado(
                G, resolution=resolucao, n_runs=n_runs, weight_attr=weight_attr
            )
        else:
            comunidades, modularidade, est = detect_communities(
                G, resolution=resolucao, n_runs=n_runs, weight_attr=weight_attr
            )
        validacao = validar_contra_laboratorios(G, comunidades) if validar_labs else {}
        vazio = float("nan")
        rows.append({
            "resolucao": resolucao,
            "comunidades": len(comunidades),
            "maior_comunidade": est["maior_comunidade"],
            "comunidades_unitarias": est["comunidades_unitarias"],
            "modularidade": modularidade,
            "modularidade_media": est["modularidade_media"],
            "modularidade_desvio": est["modularidade_desvio"],
            "ari_sementes": est["ari_medio"],
            "ari_labs": validacao.get("ari", vazio),
            "nmi_labs": validacao.get("nmi", vazio),
            "n_docentes_labs": validacao.get("n_docentes", vazio),
        })
    df = pd.DataFrame(rows)
    for coluna in ("comunidades", "maior_comunidade", "comunidades_unitarias",
                   "n_docentes_labs"):
        df[coluna] = df[coluna].map(lambda v: "" if pd.isna(v) else str(int(v)))
    return df


def escolher_resolucao(tabela: pd.DataFrame, padrao: float = 1.0,
                       margem: float = MARGEM_SELECAO_RESOLUCAO) -> tuple[float, str]:

    if tabela.empty:
        return padrao, "Sem dados para comparar resoluções; mantida a resolução 1,0."

    def normalizar(serie: pd.Series) -> pd.Series:
        lo, hi = serie.min(), serie.max()
        if hi <= lo:
            return pd.Series(0.5, index=serie.index)
        return (serie - lo) / (hi - lo)

    pontuacao = (0.5 * normalizar(tabela["modularidade"].astype(float))
                 + 0.5 * normalizar(tabela["ari_sementes"].astype(float)))
    melhor_idx = pontuacao.idxmax()
    candidatos = tabela.index[tabela["resolucao"] == padrao]
    padrao_idx = candidatos[0] if len(candidatos) else tabela.index[0]
    diferenca = float(pontuacao[melhor_idx] - pontuacao[padrao_idx])

    if melhor_idx == padrao_idx:
        return padrao, (
            "A resolução 1,0 teve a maior pontuação pelo critério interno; "
            "nenhuma outra se destacou. Laboratórios não entraram na escolha."
        )
    if diferenca < margem:
        return padrao, (
            "Nenhuma resolução se destacou pelo critério interno "
            f"(melhor ganho sobre 1,0 = {diferenca:.3f} < {margem:.2f}); "
            "mantida a resolução 1,0. Laboratórios não entraram na escolha."
        )
    return float(tabela.loc[melhor_idx, "resolucao"]), (
        "Resolução escolhida pelo critério interno (modularidade + estabilidade "
        f"entre sementes); ganho sobre 1,0 = {diferenca:.3f}. Laboratórios não "
        "entraram nessa escolha."
    )


def estabilidade_report(est: dict) -> pd.DataFrame:

    linhas = [
        ("resolução", f"{est['resolucao']:g}"),
        ("nº de sementes", str(est["n_sementes"])),
        ("melhor semente", str(est["melhor_semente"])),
        ("modularidade média entre sementes", est["modularidade_media"]),
        ("desvio-padrão da modularidade", est["modularidade_desvio"]),
        ("qualidade RBConfiguration da melhor partição", est["qualidade"]),
        ("comunidades (mín.)", str(est["comunidades_min"])),
        ("comunidades (mediana)", f"{est['comunidades_mediana']:g}"),
        ("comunidades (máx.)", str(est["comunidades_max"])),
        ("ARI médio entre sementes", est["ari_medio"]),
        ("folhas externas podadas", str(est["folhas_podadas"])),
    ]
    return pd.DataFrame(linhas, columns=["métrica", "valor"])


def labs_da_comunidade(G: nx.Graph, nodes: list) -> str:
    """Lista 'Lab (n)' dos laboratórios presentes numa comunidade."""
    counts = defaultdict(int)
    for n in nodes:
        lab = G.nodes[n]["lab"]
        if lab:
            counts[lab] += 1
    return ", ".join(f"{lab} ({c})" for lab, c in sorted(counts.items(), key=lambda x: -x[1]))


def community_report(G: nx.Graph, communities: dict, modularidade: float) -> pd.DataFrame:
    """Resumo por comunidade: tamanho, nº de professores DECOM e pesos."""
    rows = []
    for cid, nodes in communities.items():
        internal = G.subgraph(nodes)
        rows.append(
            {
                "comunidade": cid,
                "tamanho": len(nodes),
                "prof_decom": sum(1 for n in nodes if G.nodes[n]["is_decom"]),
                "labs": labs_da_comunidade(G, nodes),
                "peso_interno": sum(d["weight"] for *_, d in internal.edges(data=True)),
            }
        )
    df = pd.DataFrame(rows).sort_values("tamanho", ascending=False)
    df.attrs["modularidade"] = modularidade
    return df
