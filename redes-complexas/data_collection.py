"""Coleta de dados no OpenAlex e construção da base de coautorias."""

import json
from collections import defaultdict
from itertools import combinations

from pyalex import Works

from config import CACHE_DIR, normalize_author_id


def get_author_works(author_id: str, use_cache: bool = True) -> list:

    CACHE_DIR.mkdir(exist_ok=True)
    cache_file = CACHE_DIR / f"works_{author_id}.json"

    if use_cache and cache_file.exists():
        with cache_file.open(encoding="utf-8") as fh:
            return json.load(fh)

    works = []
    pager = Works().filter(author={"id": author_id}).paginate(per_page=200)
    for page in pager:
        works.extend(page)

    with cache_file.open("w", encoding="utf-8") as fh:
        json.dump(works, fh)
    return works


def build_collab_data(professor_ids: dict, only_decom_edges: bool = True,
                      max_authors_per_work: int | None = None):
    
    collab_edges = defaultdict(lambda: {"weight": 0, "weight_frac": 0.0})
    author_info = {}

    decom_ids = set(professor_ids.values())
    works_seen = {}            # id do artigo -> nº de autores do DECOM nele
    obras_vistas = set()       # todos os artigos únicos, inclusive os ignorados
    total_artigos_brutos = 0

    obras_por_professor = []
    contagem_autores = {}
    for aid in professor_ids.values():
        works = get_author_works(aid)
        total_artigos_brutos += len(works)
        obras_por_professor.append(works)
        for w in works:
            ids = {normalize_author_id(a["author"]["id"])
                   for a in w.get("authorships", []) if a.get("author", {}).get("id")}
            contagem_autores[w.get("id")] = len(ids)

  
    ignorados = ({w_id for w_id, n in contagem_autores.items()
                  if max_authors_per_work is not None and n > max_authors_per_work}
                 if max_authors_per_work is not None else set())

    processados = set()        # artigos já usados na montagem das arestas
    for works in obras_por_professor:
        for w in works:
            w_id = w.get("id")
            obras_vistas.add(w_id)
            if w_id in ignorados:
                continue
    
            if w_id in processados:
                continue
            processados.add(w_id)

            ids_in_work = []
            for a in w.get("authorships", []):
                raw_id = a.get("author", {}).get("id")
                if not raw_id:
                    continue

                a_id = normalize_author_id(raw_id)
                a_name = a["author"]["display_name"]
                insts = a.get("institutions", []) or []
                inst_names = {i["display_name"] for i in insts if i.get("display_name")}
                countries = {i["country_code"] for i in insts if i.get("country_code")}

                if a_id not in author_info:
                    author_info[a_id] = {
                        "name": a_name,
                        "institutions": set(),
                        "countries": set(),
                    }
                author_info[a_id]["institutions"] |= inst_names
                author_info[a_id]["countries"] |= countries
                ids_in_work.append(a_id)

            ids_in_work = sorted(set(ids_in_work))

            # Marca quais professores do DECOM estão neste artigo.
            profs_no_artigo = decom_ids & set(ids_in_work)
            works_seen[w_id] = len(profs_no_artigo)

            if len(ids_in_work) < 2:
                continue

            peso_frac = 1.0 / (len(ids_in_work) - 1)
            for a1, a2 in combinations(ids_in_work, 2):
                if only_decom_edges and a1 not in decom_ids and a2 not in decom_ids:
                    continue
                collab_edges[(a1, a2)]["weight"] += 1
                collab_edges[(a1, a2)]["weight_frac"] += peso_frac

    # Um artigo só é útil se tiver pelo menos um autor do DECOM com ID válido.
    artigos_uteis = sum(1 for v in works_seen.values() if v > 0)
    stats = {
        "total_consultas_autores": len(professor_ids),
        "total_artigos_brutos": total_artigos_brutos,
        "artigos_unicos": len(obras_vistas),
        "artigos_ignorados_muitos_autores": len(ignorados),
        "artigos_com_decom": artigos_uteis,
        "artigos_descartados_sem_decom": len(works_seen) - artigos_uteis,
        "artigos_repetidos_entre_professores": total_artigos_brutos - len(obras_vistas),
        "max_autores_por_artigo": max_authors_per_work,
    }
    return collab_edges, author_info, stats