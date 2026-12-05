
from datetime import datetime

import pandas as pd

from centrality import (
    centralidades,
    intermediacao_ponderada,
    most_influential,
    most_influential_decom,
    pagerank_ponderado,
)
from communities import (
    N_SEMENTES,
    community_report,
    detect_communities,
    detect_communities_podado,
    escolher_resolucao,
    ari_entre_rotulos,
    estabilidade_report,
    tabela_resolucoes,
    validar_contra_laboratorios,
)
from config import (
    ID_TO_NAME,
    LIMITES_SENSIBILIDADE_AUTORES,
    MAX_AUTHORS_PER_WORK,
    PROFESSORES_SEM_ID_OPENALEX,
    PROFESSOR_IDS,
    PROFESSOR_LAB,
    REPORT_PATH,
    USAR_PESO_FRACIONARIO_NAS_COMUNIDADES,
    UFOP_NAME,
)
from contacts import (
    external_contacts,
    inter_lab_contacts,
    international_contacts,
    top_contact_per_professor,
)
from data_collection import build_collab_data
from graphs import (
    build_graph,
    build_graph_decom_only,
    build_graph_ufop_only,
    export_graphs,
)
from report import Reporter


def sensibilidade_limite_autores(professor_ids: dict, professor_lab: dict) -> tuple:
    
    rows = []
    particoes = {}
    for limite in dict.fromkeys(LIMITES_SENSIBILIDADE_AUTORES):
        collab_edges, author_info, _ = build_collab_data(
            professor_ids, max_authors_per_work=limite
        )
        G = build_graph(collab_edges, author_info, professor_ids, professor_lab)
        pagerank = pagerank_ponderado(G)
        intermediacao = intermediacao_ponderada(G)
        decom = [n for n, d in G.nodes(data=True) if d["is_decom"]]

        lider_pr = max(decom, key=lambda n: pagerank[n]) if decom else None
        lider_inter = max(decom, key=lambda n: intermediacao[n]) if decom else None
        for peso in ("weight_frac", "weight"):
            comunidades, modularidade, _ = detect_communities_podado(
                G, n_runs=N_SEMENTES, weight_attr=peso
            )
            particoes[(limite, peso)] = comunidades
            rows.append({
                "filtro": limite if limite is not None else "sem limite",
                "peso": "fracionário" if peso == "weight_frac" else "contagem",
                "nós": G.number_of_nodes(),
                "arestas": G.number_of_edges(),
                "comunidades": len(comunidades),
                "maior_comunidade": max((len(n) for n in comunidades.values()), default=0),
                "modularidade": modularidade,
                "líder_page_rank": G.nodes[lider_pr]["name"] if lider_pr else "",
                "líder_intermediação": G.nodes[lider_inter]["name"] if lider_inter else "",
            })

    chave_com = (MAX_AUTHORS_PER_WORK, "weight_frac")
    chave_sem = (None, "weight_frac")
    if chave_com in particoes and chave_sem in particoes:
        com, sem = particoes[chave_com], particoes[chave_sem]
        mapa_com = {n: cid for cid, grupo in com.items() for n in grupo}
        mapa_sem = {n: cid for cid, grupo in sem.items() for n in grupo}
        comuns = sorted(set(mapa_com) & set(mapa_sem))
        ari = (ari_entre_rotulos([mapa_com[n] for n in comuns],
                                 [mapa_sem[n] for n in comuns]) if len(comuns) > 1 else 0.0)
        maior_com = max((len(g) for g in com.values()), default=0)
        maior_sem = max((len(g) for g in sem.values()), default=0)
        semelhante = (ari >= 0.9
                      and abs(maior_com - maior_sem) <= max(1, 0.1 * max(maior_com, maior_sem)))
        if semelhante:
            comentario = (
                f"Com peso fracionário, a divisão dos autores presentes nas duas "
                f"redes é praticamente a mesma (ARI = {ari:.3f}; maior comunidade "
                f"{maior_com} vs {maior_sem}). As {len(sem) - len(com)} comunidades "
                "extras sem filtro são folhas acrescentadas por artigos massivos: "
                "o filtro é em grande parte redundante para a estrutura das "
                "comunidades. Ainda assim, o filtro de 30 permanece como padrão e "
                "continua afetando nós, arestas, centralidades e contatos."
            )
        else:
            comentario = (
                f"Mesmo com peso fracionário, o filtro muda as comunidades "
                f"(ARI = {ari:.3f} nos autores comuns; maior comunidade "
                f"{maior_com} vs {maior_sem}): ele não é redundante e o filtro "
                "de 30 permanece como padrão."
            )
    else:
        comentario = "Não foi possível comparar o filtro com peso fracionário."
    return pd.DataFrame(rows), comentario


def main() -> None:
    collab_edges, author_info, stats = build_collab_data(
        PROFESSOR_IDS, max_authors_per_work=MAX_AUTHORS_PER_WORK
    )
    G = build_graph(collab_edges, author_info, PROFESSOR_IDS, PROFESSOR_LAB)
    peso_comunidades = ("weight_frac" if USAR_PESO_FRACIONARIO_NAS_COMUNIDADES else "weight")

    # Os três grafos pedidos no projeto.
    G_ufop = build_graph_ufop_only(G)
    G_decom = build_graph_decom_only(G, PROFESSOR_IDS)
    redes = {
        "apenas_decom": G_decom,
        "apenas_ufop": G_ufop,
        "todas": G,
    }

    rep = Reporter()
    rep.emit("# Análise da rede de colaborações do DECOM (UFOP)")
    rep.emit("")
    rep.emit(f"Documento gerado automaticamente por `main.py` "
             f"em {datetime.now().strftime('%d/%m/%Y %H:%M')}.")
    rep.emit("")
    rep.emit(f"- Instituição de referência: **{UFOP_NAME}**")
    rep.emit(f"- Professores do DECOM consultados: **{len(PROFESSOR_IDS)}**")
    rep.emit(f"- Sem ID encontrado no OpenAlex (**{len(PROFESSORES_SEM_ID_OPENALEX)}**, "
             f"fora da análise): {', '.join(PROFESSORES_SEM_ID_OPENALEX)}")
    rep.emit("")

    rep.section("0. DIAGNÓSTICO DA COLETA")
    rep.table(pd.DataFrame([
        ("Professores consultados", stats["total_consultas_autores"]),
        ("Artigos lidos (com repetição)", stats["total_artigos_brutos"]),
        ("Artigos únicos (após deduplicar)", stats["artigos_unicos"]),
        ("Artigos repetidos entre professores", stats["artigos_repetidos_entre_professores"]),
        ("Artigos com autor do DECOM", stats["artigos_com_decom"]),
        ("Artigos descartados (sem autor DECOM)", stats["artigos_descartados_sem_decom"]),
        ("Limite de autores por artigo", MAX_AUTHORS_PER_WORK),
        ("Artigos ignorados (acima do limite)", stats["artigos_ignorados_muitos_autores"]),
    ], columns=["métrica", "valor"]))

    n_dec = sum(1 for _, d in G.nodes(data=True) if d["is_decom"])
    n_ext = G.number_of_nodes() - n_dec
    rep.emit(f"\nGrafo completo: **{G.number_of_nodes()} nós**, "
             f"**{G.number_of_edges()} arestas** "
             f"({n_dec} professores DECOM + {n_ext} colaboradores).")
    sem_aresta = [ID_TO_NAME[n] for n, d in G.nodes(data=True)
                  if d["is_decom"] and G.degree(n) == 0]
    if sem_aresta:
        rep.emit(f"\nProfessores sem nenhuma coautoria no acervo: {sem_aresta}")
    n_isolados = sum(1 for n in G.nodes if G.degree(n) == 0)
    if n_isolados:
        rep.emit(f"\nNós isolados (grau 0, sem par no grafo): {n_isolados} "
                 "-> ficam fora das comunidades; não afetam as respostas")

    rep.section("0.1 SENSIBILIDADE AO LIMITE DE AUTORES POR ARTIGO")
    rep.emit(
        "Uma colaboração massiva gera muitas arestas de peso 1 entre autores que "
        "provavelmente nunca colaboraram diretamente. A tabela combina o filtro "
        f"de **{MAX_AUTHORS_PER_WORK} autores** (padrão) com a ausência de filtro e "
        "o peso fracionário com o peso em contagem nas comunidades. A poda de "
        "folhas externas é aplicada à rede completa."
    )
    tabela_sens, comentario_sens = sensibilidade_limite_autores(PROFESSOR_IDS, PROFESSOR_LAB)
    rep.table(tabela_sens.round(4))
    rep.emit(f"\n{comentario_sens}")

    rep.section("(a) NÓS MAIS INFLUENTES POR REDE")
    for label, rede in redes.items():
        rep.emit(f"\n### Rede **{label}** — {rede.number_of_nodes()} nós, "
                 f"{rede.number_of_edges()} arestas")
        rank = centralidades(rede)
        if label == "apenas_decom":
            rep.emit("\nProfessores do DECOM:")
            rep.table(most_influential(rank).round(4))
            continue
        rep.emit("\nTodos os nós da rede:")
        rep.table(most_influential(rank).round(4))
        rep.emit("\nProfessores do DECOM presentes nesta rede:")
        rep.table(most_influential_decom(rank).round(4))

    rep.section("(b) COMUNIDADES (Leiden) POR REDE")
    rep.emit(
        f"Peso usado nas comunidades: `{peso_comunidades}` "
        "(as centralidades e as tabelas de contatos continuam usando `weight`). "
        f"Cada resolução roda com as sementes 0..{N_SEMENTES - 1} e a melhor "
        "partição é a de maior qualidade. A resolução é escolhida por critério "
        "interno (modularidade + estabilidade entre sementes); laboratórios "
        "não entram nessa escolha."
    )
    for label, rede in redes.items():
        poda = label in {"apenas_ufop", "todas"}
        tabela_res = tabela_resolucoes(
            rede, weight_attr=peso_comunidades, n_runs=N_SEMENTES,
            poda=poda, validar_labs=(label == "apenas_decom"),
        )
        resolucao, motivo = escolher_resolucao(tabela_res)
        detectar = detect_communities_podado if poda else detect_communities
        comunidades, modularidade, est = detectar(
            rede, resolution=resolucao, n_runs=N_SEMENTES, weight_attr=peso_comunidades
        )
        crep = community_report(rede, comunidades, modularidade)

        rep.emit(f"\n### Rede **{label}** — {rede.number_of_nodes()} nós, "
                 f"{rede.number_of_edges()} arestas")
        rep.emit(f"\nParâmetros: resolução **{resolucao}**, **{N_SEMENTES} sementes** "
                 f"(0..{N_SEMENTES - 1}), peso **`{peso_comunidades}`**, poda de "
                 f"folhas externas: **{'sim' if poda else 'não'}**. {motivo}")
        rep.table(crep)
        rep.emit(f"\nModularidade: **{modularidade:.3f}** — modularidade clássica "
                 f"(resolução 1) calculada com `{peso_comunidades}`; mede o quanto "
                 "a divisão em comunidades é melhor que o acaso (valores > 0,3 "
                 "indicam estrutura comunitária clara)")
        if poda:
            rep.emit(
                f"\nPoda: {est['folhas_podadas']} nós não docentes de grau 1 foram "
                "removidos antes do Leiden e devolvidos à comunidade do único "
                "vizinho. Modularidade e nº de comunidades vêm da partição do "
                "grafo podado; os tamanhos acima são do grafo completo."
            )
        else:
            rep.emit("\nPoda: não aplicada na rede apenas_decom "
                     f"({est['folhas_podadas']} folhas externas).")
        rep.emit("\nEstabilidade entre sementes:")
        rep.table(estabilidade_report(est).round(4))
        rep.emit("\nSensibilidade à resolução (critério interno; ARI/NMI contra "
                 "laboratórios são apenas análise de sensibilidade):")
        rep.table(tabela_res.round(4))
        if label == "apenas_decom":
            validacao = validar_contra_laboratorios(rede, comunidades)
            rep.emit(
                f"\nValidação contra laboratórios: ARI = **{validacao['ari']:.3f}**, "
                f"NMI = **{validacao['nmi']:.3f}** "
                f"({validacao['n_docentes']} docentes com laboratório mapeado, "
                f"{validacao['n_laboratorios']} laboratórios, "
                f"{validacao['n_comunidades']} comunidades entre eles). Esses "
                "valores não foram usados para escolher a resolução."
            )
        rep.emit("\nMembros de cada comunidade:")
        for cid, nodes in sorted(comunidades.items(), key=lambda x: -len(x[1])):
            membros = sorted(rede.nodes[n]["name"] for n in nodes)
            rep.emit(f"- **[{cid}]** ({len(membros)}) {membros}")

    rep.section("(c) CONTATOS RELEVANTES ENTRE LABORATÓRIOS")
    rep.table(inter_lab_contacts(G, PROFESSOR_IDS, PROFESSOR_LAB))

    rep.section("(d) CONTATOS FORA DA UFOP")
    rep.table(external_contacts(G, PROFESSOR_IDS))

    rep.section("(e) CONTATOS INTERNACIONAIS")
    rep.table(international_contacts(G, PROFESSOR_IDS))

    rep.section("(f) CONTATO MAIS IMPORTANTE DE CADA PROFESSOR")
    rep.table(top_contact_per_professor(G, PROFESSOR_IDS))

    # Exporta os três grafos (DECOM, UFOP e rede completa)
    rep.section("VISUALIZAÇÃO")
    for label, g in redes.items():
        rep.emit(f"- **{label}**: {g.number_of_nodes()} nós, "
                 f"{g.number_of_edges()} arestas -> "
                 f"`decom_rede_colaboracao_{label}.gexf` / "
                 f"`.html`")
    export_graphs(redes)

    rep.save(REPORT_PATH)
    print(f"\nRelatório Markdown: {REPORT_PATH}")


if __name__ == "__main__":
    main()
