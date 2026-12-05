"""Configuração da análise da rede de colaborações do DECOM (UFOP)."""

from pathlib import Path

import pyalex

pyalex.config.email = "maria.cmm@aluno.ufop.edu.br"

UFOP_NAME = "Universidade Federal de Ouro Preto"

PROFESSOR_IDS = {
    "Aline Norberta de Brito": "A5063286267",
    "Anderson Almeida Ferreira": "A5011076740",
    "Andrea Gomes Campos": "A5040077481",
    "Carlos Frederico M. C. Cavalcanti": "A5007189222",
    "Carlos Henrique Gomes Ferreira": "A5037057466",
    "Daniel Ludovico Guidoni": "A5076119699",
    "Eduardo José da Silva Luz": "A5015475283",
    "Euler Horta Marinho": "A5015815998",
    "Fernanda Sumika Hojo de Souza":"A5015109379",
    "Fernando Cortez Sica" : "A5037450766",
    "Gladston Juliano Prates Moreira": "A5015111666",
    "Guilherme Tavares de Assis": "A5102709148",
    "Guillermo Cámara Chávez": "A5011988914",
    "Gustavo Peixoto Silva": "A5021912933",
    "Ivair Ramos Silva": "A5038369233",
    "Jadson Castro Gertrudes": "A5068098943",
    "José Romildo Malaquias": "A5080360895",
    "Joubert de Castro Lima": "A5036221107",
    "Luiz Carlos Bambirra Torres": "A5021300796",
    #"Marcelo Luiz Silva": "", - Nao encontrado
    "Marco Antonio Moreira de Carvalho": "A5061250123",
    "Pablo Luiz Araújo Munhoz": "A5078466925",
    "Pedro Henrique Lopes Silva": "A5100363287",
    "Puca Huachi Vaz Penna": "A5069707894",
    "Racyus Delano Garcia Pacífico": "A5040197766",
    "Rafael Alves Bonfim de Queiroz": "A5089291101",
    "Reinaldo Silva Fortes": "A5085777231",
    "Ricardo Augusto Rabelo Oliveira": "A5067556320",
    "Rodrigo César Pedrosa Silva": "A5055102966",
    "Rodrigo Geraldo Ribeiro": "A5061049872",
    "Saul Emanuel Delabrida Silva": "A5085041285",
    "Tiago Garcia de Senna Carneiro": "A5027728068",
    "Valéria de Carvalho Santos": "A5084081999",
    "Vander Luis de Souza Freitas": "A5058053632",
    #"Vinicius Antonio de Oliveira Martins": - Nao encontrado
}

PROFESSOR_LAB = {
    "Aline Norberta de Brito": "XR4GOOD",
    "Anderson Almeida Ferreira": "GAID",
    "Andrea Gomes Campos": "XR4GOOD",
    "Carlos Frederico M. C. Cavalcanti": "KyptoLab",
    "Carlos Henrique Gomes Ferreira": "CSI Lab",
    "Daniel Ludovico Guidoni": "LCAD",
    "Eduardo José da Silva Luz": "CSI Lab",
    "Euler Horta Marinho": "Sem laboratório",
    "Fernanda Sumika Hojo de Souza":"LCAD",
    "Fernando Cortez Sica" : "Sem laboratório",
    "Gladston Juliano Prates Moreira": "CSI Lab",
    "Guilherme Tavares de Assis": "GAID",
    "Guillermo Cámara Chávez": "Sem laboratório",
    "Gustavo Peixoto Silva": "Sem laboratório",
    "Ivair Ramos Silva": "CSI Lab",
    "Jadson Castro Gertrudes": "CSI Lab",
    "José Romildo Malaquias": "Sem laboratório",
    "Joubert de Castro Lima": "Sem laboratório",
    "Luiz Carlos Bambirra Torres": "Sem laboratório",
    #"Marcelo Luiz Silva": "", - Nao encontrado
    "Marco Antonio Moreira de Carvalho": "GOAL",
    "Pablo Luiz Araújo Munhoz": "GOAL",
    "Pedro Henrique Lopes Silva": "CSI Lab",
    "Puca Huachi Vaz Penna": "GOAL",
    "Racyus Delano Garcia Pacífico": "Sem laboratório",
    "Rafael Alves Bonfim de Queiroz": "LCAD",
    "Reinaldo Silva Fortes": "XR4GOOD",
    "Ricardo Augusto Rabelo Oliveira": "iMobilis",
    "Rodrigo César Pedrosa Silva": "CSI Lab",
    "Rodrigo Geraldo Ribeiro": "XR4GOOD",
    "Saul Emanuel Delabrida Silva": "XR4GOOD",
    "Tiago Garcia de Senna Carneiro": "TerraLAB",
    "Valéria de Carvalho Santos": "CSI Lab",
    "Vander Luis de Souza Freitas": "CSI Lab",
    #"Vinicius Antonio de Oliveira Martins": - Nao encontrado
}

# Professores do DECOM sem ID encontrado no OpenAlex (fora da análise).
PROFESSORES_SEM_ID_OPENALEX = [
    "Marcelo Luiz Silva",
    "Vinicius Antonio de Oliveira Martins",
]

LAB_SEM_LABORATORIO = "Sem laboratório"

USAR_PESO_FRACIONARIO_NAS_COMUNIDADES = True

MAX_AUTHORS_PER_WORK = 30

LIMITES_SENSIBILIDADE_AUTORES = [MAX_AUTHORS_PER_WORK, None]

# Pasta de cache das respostas da API.
CACHE_DIR = Path(".cache_openalex")

# Documento Markdown com todos os resultados.
REPORT_PATH = Path("decom_rede_colaboracao_resultados.md")


def normalize_author_id(aid: str) -> str:
    """Aceita tanto 'A123...' quanto a URL completa do OpenAlex."""
    return aid.rstrip("/").split("/")[-1]


PROFESSOR_IDS = {name: normalize_author_id(aid) for name, aid in PROFESSOR_IDS.items()}
ID_TO_NAME = {aid: name for name, aid in PROFESSOR_IDS.items()}
