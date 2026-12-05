"""Análises de contatos: entre laboratórios, fora da UFOP e internacionais."""

from itertools import combinations

import networkx as nx
import pandas as pd

from config import ID_TO_NAME, LAB_SEM_LABORATORIO, UFOP_NAME
from graphs import is_ufop


def inter_lab_contacts(G: nx.Graph, professor_ids: dict, professor_lab: dict) -> pd.DataFrame:

    rows = []
    decom_ids = list(professor_ids.values())

    for a1, a2 in combinations(decom_ids, 2):
        if not G.has_edge(a1, a2):
            continue
        n1, n2 = ID_TO_NAME[a1], ID_TO_NAME[a2]
        lab1, lab2 = professor_lab.get(n1), professor_lab.get(n2)
        if not lab1 or not lab2:
            continue
        if lab1 == LAB_SEM_LABORATORIO or lab2 == LAB_SEM_LABORATORIO:
            continue
        if lab1 == lab2:
            continue
        rows.append((n1, lab1, n2, lab2, G[a1][a2]["weight"]))

    return pd.DataFrame(
        rows, columns=["professor_1", "lab_1", "professor_2", "lab_2", "peso"]
    ).sort_values("peso", ascending=False)


def external_contacts(G: nx.Graph, professor_ids: dict, ufop_name: str = UFOP_NAME) -> pd.DataFrame:

    rows = []
    for name, aid in professor_ids.items():
        if aid not in G:
            rows.append((name, 0, 0, 0, 0))
            continue
        externos = desconhecidos = peso_ext = peso_desc = 0
        for neighbor in G.neighbors(aid):
            nd = G.nodes[neighbor]
            if is_ufop(nd, ufop_name):
                continue
            w = G[aid][neighbor]["weight"]
            if nd["institutions"]:          # tem afiliação e não é UFOP -> externo
                externos += 1
                peso_ext += w
            else:                            # sem afiliação -> desconhecido
                desconhecidos += 1
                peso_desc += w
        rows.append((name, externos, peso_ext, desconhecidos, peso_desc))

    return pd.DataFrame(
        rows,
        columns=["professor", "colaboradores_externos", "peso_externo",
                 "colaboradores_sem_afiliacao", "peso_sem_afiliacao"],
    ).sort_values("peso_externo", ascending=False)


def international_contacts(G: nx.Graph, professor_ids: dict) -> pd.DataFrame:

    rows = []
    for name, aid in professor_ids.items():
        if aid not in G:
            rows.append((name, 0, 0, ""))
            continue
        n_intl = peso_intl = 0
        paises = set()
        for neighbor in G.neighbors(aid):
            countries = G.nodes[neighbor]["countries"]
            estrangeiros = countries - {"BR"}
            if estrangeiros:
                n_intl += 1
                peso_intl += G[aid][neighbor]["weight"]
                paises |= estrangeiros
        rows.append((name, n_intl, peso_intl, ", ".join(sorted(paises))))

    df = pd.DataFrame(
        rows,
        columns=["professor", "colaboradores_intl", "peso_intl", "paises"],
    )
    return df.sort_values("peso_intl", ascending=False)


def top_contact_per_professor(G: nx.Graph, professor_ids: dict,
                              ufop_name: str = UFOP_NAME) -> pd.DataFrame:

    rows = []
    for name, aid in professor_ids.items():
        if aid not in G:
            rows.append((name, "SEM DADOS NA OPENALEX", "", "", 0, ""))
            continue
        neighbors = list(G.neighbors(aid))
        if not neighbors:
            rows.append((name, "SEM COLABORADORES", "", "", 0, ""))
            continue
        top = max(neighbors, key=lambda n: (G[aid][n]["weight"], n))
        top_info = G.nodes[top]
        dentro = is_ufop(top_info, ufop_name)
        situacao = (
            "UFOP" if dentro
            else "Fora da UFOP" if top_info["institutions"]
            else "Sem afiliação"
        )
        rows.append(
            (
                name,
                top_info["name"],
                ", ".join(sorted(top_info["institutions"])) or "desconhecida",
                ", ".join(sorted(top_info["countries"])) or "desconhecido",
                G[aid][top]["weight"],
                situacao,
            )
        )

    return pd.DataFrame(
        rows,
        columns=["professor", "contato_principal", "instituicoes", "paises", "peso", "situacao"],
    )
