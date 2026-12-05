# Análise da rede de colaborações do DECOM (UFOP)

Documento gerado automaticamente por `main.py` em 29/11/2026 12:07.

- Instituição de referência: **Universidade Federal de Ouro Preto**
- Professores do DECOM consultados: **33**
- Sem ID encontrado no OpenAlex (**2**, fora da análise): Marcelo Luiz Silva, Vinicius Antonio de Oliveira Martins


## 0. DIAGNÓSTICO DA COLETA

| métrica | valor |
| --- | --- |
| Professores consultados | 33 |
| Artigos lidos (com repetição) | 1761 |
| Artigos únicos (após deduplicar) | 1454 |
| Artigos repetidos entre professores | 307 |
| Artigos com autor do DECOM | 1451 |
| Artigos descartados (sem autor DECOM) | 0 |
| Limite de autores por artigo | 30 |
| Artigos ignorados (acima do limite) | 3 |


Grafo completo: **1986 nós**, **2549 arestas** (33 professores DECOM + 1953 colaboradores).

## 0.1 SENSIBILIDADE AO LIMITE DE AUTORES POR ARTIGO

Uma colaboração massiva gera muitas arestas de peso 1 entre autores que provavelmente nunca colaboraram diretamente. A tabela combina o filtro de **30 autores** (padrão) com a ausência de filtro e o peso fracionário com o peso em contagem nas comunidades. A poda de folhas externas é aplicada à rede completa.
| filtro | peso | nós | arestas | comunidades | maior_comunidade | modularidade | líder_page_rank | líder_intermediação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 30 | fracionário | 1986 | 2549 | 13 | 449 | 0.5320 | Ricardo Augusto Rabelo Oliveira | Andrea Gomes Campos |
| 30 | contagem | 1986 | 2549 | 11 | 572 | 0.5455 | Ricardo Augusto Rabelo Oliveira | Andrea Gomes Campos |
| sem limite | fracionário | 2161 | 2637 | 103 | 499 | 0.5319 | Ricardo Augusto Rabelo Oliveira | Ricardo Augusto Rabelo Oliveira |
| sem limite | contagem | 2161 | 2637 | 101 | 622 | 0.5454 | Ricardo Augusto Rabelo Oliveira | Ricardo Augusto Rabelo Oliveira |


Mesmo com peso fracionário, o filtro muda as comunidades (ARI = 1.000 nos autores comuns; maior comunidade 449 vs 499): ele não é redundante e o filtro de 30 permanece como padrão.

## (a) NÓS MAIS INFLUENTES POR REDE


### Rede **apenas_decom** — 33 nós, 59 arestas

Professores do DECOM:
| nome | decom | lab | grau | grau_pond | intermediacao | pagerank |
| --- | --- | --- | --- | --- | --- | --- |
| Eduardo José da Silva Luz | sim | CSI Lab | 13 | 126 | 0.2550 | 0.1282 |
| Gladston Juliano Prates Moreira | sim | CSI Lab | 11 | 114 | 0.0877 | 0.1198 |
| Saul Emanuel Delabrida Silva | sim | XR4GOOD | 8 | 68 | 0.3004 | 0.0762 |
| Ricardo Augusto Rabelo Oliveira | sim | iMobilis | 4 | 70 | 0.0444 | 0.0727 |
| Pedro Henrique Lopes Silva | sim | CSI Lab | 9 | 64 | 0.0444 | 0.0679 |
| Andrea Gomes Campos | sim | XR4GOOD | 9 | 54 | 0.2399 | 0.0585 |
| Daniel Ludovico Guidoni | sim | LCAD | 3 | 52 | 0.0444 | 0.0437 |
| Vander Luis de Souza Freitas | sim | CSI Lab | 8 | 41 | 0.0000 | 0.0434 |
| Fernanda Sumika Hojo de Souza | sim | LCAD | 3 | 51 | 0.0000 | 0.0428 |
| Joubert de Castro Lima | sim | Sem laboratório | 4 | 14 | 0.0867 | 0.0403 |
| Reinaldo Silva Fortes | sim | XR4GOOD | 8 | 24 | 0.1230 | 0.0375 |
| Anderson Almeida Ferreira | sim | GAID | 4 | 10 | 0.0444 | 0.0271 |
| Jadson Castro Gertrudes | sim | CSI Lab | 7 | 19 | 0.0000 | 0.0244 |
| Carlos Frederico M. C. Cavalcanti | sim | KyptoLab | 2 | 19 | 0.0000 | 0.0225 |
| Marco Antonio Moreira de Carvalho | sim | GOAL | 2 | 7 | 0.0000 | 0.0215 |


### Rede **apenas_ufop** — 526 nós, 910 arestas

Todos os nós da rede:
| nome | decom | lab | grau | grau_pond | intermediacao | pagerank |
| --- | --- | --- | --- | --- | --- | --- |
| Andrea Gomes Campos | sim | XR4GOOD | 101 | 290 | 0.5287 | 0.0540 |
| Ricardo Augusto Rabelo Oliveira | sim | iMobilis | 78 | 355 | 0.3494 | 0.0533 |
| Eduardo José da Silva Luz | sim | CSI Lab | 103 | 320 | 0.4272 | 0.0504 |
| Saul Emanuel Delabrida Silva | sim | XR4GOOD | 94 | 292 | 0.3610 | 0.0495 |
| Gladston Juliano Prates Moreira | sim | CSI Lab | 75 | 256 | 0.1488 | 0.0394 |
| Carlos Henrique Gomes Ferreira | sim | CSI Lab | 29 | 67 | 0.0863 | 0.0200 |
| Anderson Almeida Ferreira | sim | GAID | 30 | 98 | 0.1226 | 0.0189 |
| Pedro Henrique Lopes Silva | sim | CSI Lab | 37 | 119 | 0.0110 | 0.0174 |
| Daniel Ludovico Guidoni | sim | LCAD | 20 | 184 | 0.1383 | 0.0173 |
| Joubert de Castro Lima | sim | Sem laboratório | 28 | 70 | 0.0948 | 0.0165 |
| Tiago Garcia de Senna Carneiro | sim | TerraLAB | 25 | 48 | 0.0714 | 0.0160 |
| Reinaldo Silva Fortes | sim | XR4GOOD | 42 | 75 | 0.2176 | 0.0160 |
| Vander Luis de Souza Freitas | sim | CSI Lab | 37 | 91 | 0.0187 | 0.0145 |
| Puca Huachi Vaz Penna | sim | GOAL | 19 | 62 | 0.0587 | 0.0136 |
| Rodrigo César Pedrosa Silva | sim | CSI Lab | 25 | 85 | 0.0808 | 0.0134 |


Professores do DECOM presentes nesta rede:
| nome | lab | grau_pond | intermediacao | pagerank |
| --- | --- | --- | --- | --- |
| Andrea Gomes Campos | XR4GOOD | 290 | 0.5287 | 0.0540 |
| Ricardo Augusto Rabelo Oliveira | iMobilis | 355 | 0.3494 | 0.0533 |
| Eduardo José da Silva Luz | CSI Lab | 320 | 0.4272 | 0.0504 |
| Saul Emanuel Delabrida Silva | XR4GOOD | 292 | 0.3610 | 0.0495 |
| Gladston Juliano Prates Moreira | CSI Lab | 256 | 0.1488 | 0.0394 |
| Carlos Henrique Gomes Ferreira | CSI Lab | 67 | 0.0863 | 0.0200 |
| Anderson Almeida Ferreira | GAID | 98 | 0.1226 | 0.0189 |
| Pedro Henrique Lopes Silva | CSI Lab | 119 | 0.0110 | 0.0174 |
| Daniel Ludovico Guidoni | LCAD | 184 | 0.1383 | 0.0173 |
| Joubert de Castro Lima | Sem laboratório | 70 | 0.0948 | 0.0165 |
| Tiago Garcia de Senna Carneiro | TerraLAB | 48 | 0.0714 | 0.0160 |
| Reinaldo Silva Fortes | XR4GOOD | 75 | 0.2176 | 0.0160 |
| Vander Luis de Souza Freitas | CSI Lab | 91 | 0.0187 | 0.0145 |
| Puca Huachi Vaz Penna | GOAL | 62 | 0.0587 | 0.0136 |
| Rodrigo César Pedrosa Silva | CSI Lab | 85 | 0.0808 | 0.0134 |


### Rede **todas** — 1986 nós, 2549 arestas

Todos os nós da rede:
| nome | decom | lab | grau | grau_pond | intermediacao | pagerank |
| --- | --- | --- | --- | --- | --- | --- |
| Ricardo Augusto Rabelo Oliveira | sim | iMobilis | 208 | 587 | 0.4817 | 0.0409 |
| Daniel Ludovico Guidoni | sim | LCAD | 178 | 608 | 0.3056 | 0.0345 |
| Andrea Gomes Campos | sim | XR4GOOD | 176 | 434 | 0.5199 | 0.0314 |
| Rodrigo César Pedrosa Silva | sim | CSI Lab | 154 | 268 | 0.1348 | 0.0288 |
| Rafael Alves Bonfim de Queiroz | sim | LCAD | 131 | 219 | 0.1181 | 0.0276 |
| Eduardo José da Silva Luz | sim | CSI Lab | 153 | 396 | 0.4452 | 0.0265 |
| Saul Emanuel Delabrida Silva | sim | XR4GOOD | 147 | 387 | 0.2746 | 0.0256 |
| Carlos Henrique Gomes Ferreira | sim | CSI Lab | 111 | 253 | 0.0973 | 0.0228 |
| Gladston Juliano Prates Moreira | sim | CSI Lab | 109 | 328 | 0.0924 | 0.0211 |
| Luiz Carlos Bambirra Torres | sim | Sem laboratório | 88 | 221 | 0.0825 | 0.0202 |
| Anderson Almeida Ferreira | sim | GAID | 93 | 190 | 0.0903 | 0.0179 |
| Guillermo Cámara Chávez | sim | Sem laboratório | 81 | 183 | 0.0730 | 0.0165 |
| Tiago Garcia de Senna Carneiro | sim | TerraLAB | 78 | 136 | 0.0923 | 0.0153 |
| Fernanda Sumika Hojo de Souza | sim | LCAD | 91 | 282 | 0.0303 | 0.0151 |
| Pedro Henrique Lopes Silva | sim | CSI Lab | 90 | 191 | 0.1183 | 0.0142 |


Professores do DECOM presentes nesta rede:
| nome | lab | grau_pond | intermediacao | pagerank |
| --- | --- | --- | --- | --- |
| Ricardo Augusto Rabelo Oliveira | iMobilis | 587 | 0.4817 | 0.0409 |
| Daniel Ludovico Guidoni | LCAD | 608 | 0.3056 | 0.0345 |
| Andrea Gomes Campos | XR4GOOD | 434 | 0.5199 | 0.0314 |
| Rodrigo César Pedrosa Silva | CSI Lab | 268 | 0.1348 | 0.0288 |
| Rafael Alves Bonfim de Queiroz | LCAD | 219 | 0.1181 | 0.0276 |
| Eduardo José da Silva Luz | CSI Lab | 396 | 0.4452 | 0.0265 |
| Saul Emanuel Delabrida Silva | XR4GOOD | 387 | 0.2746 | 0.0256 |
| Carlos Henrique Gomes Ferreira | CSI Lab | 253 | 0.0973 | 0.0228 |
| Gladston Juliano Prates Moreira | CSI Lab | 328 | 0.0924 | 0.0211 |
| Luiz Carlos Bambirra Torres | Sem laboratório | 221 | 0.0825 | 0.0202 |
| Anderson Almeida Ferreira | GAID | 190 | 0.0903 | 0.0179 |
| Guillermo Cámara Chávez | Sem laboratório | 183 | 0.0730 | 0.0165 |
| Tiago Garcia de Senna Carneiro | TerraLAB | 136 | 0.0923 | 0.0153 |
| Fernanda Sumika Hojo de Souza | LCAD | 282 | 0.0303 | 0.0151 |
| Pedro Henrique Lopes Silva | CSI Lab | 191 | 0.1183 | 0.0142 |


## (b) COMUNIDADES (Leiden) POR REDE

Peso usado nas comunidades: `weight_frac` (as centralidades e as tabelas de contatos continuam usando `weight`). Cada resolução roda com as sementes 0..49 e a melhor partição é a de maior qualidade. A resolução é escolhida por critério interno (modularidade + estabilidade entre sementes); laboratórios não entram nessa escolha.

### Rede **apenas_decom** — 33 nós, 59 arestas

Parâmetros: resolução **0.75**, **50 sementes** (0..49), peso **`weight_frac`**, poda de folhas externas: **não**. Resolução escolhida pelo critério interno (modularidade + estabilidade entre sementes); ganho sobre 1,0 = 0.240. Laboratórios não entraram nessa escolha.
| comunidade | tamanho | prof_decom | labs | peso_interno |
| --- | --- | --- | --- | --- |
| 0 | 11 | 11 | CSI Lab (9), Sem laboratório (1), LCAD (1) | 185 |
| 1 | 6 | 6 | XR4GOOD (4), KyptoLab (1), iMobilis (1) | 100 |
| 2 | 3 | 3 | TerraLAB (1), GOAL (1), Sem laboratório (1) | 11 |
| 4 | 2 | 2 | GAID (2) | 6 |
| 3 | 2 | 2 | LCAD (2) | 49 |
| 5 | 1 | 1 | Sem laboratório (1) | 0 |
| 6 | 1 | 1 | Sem laboratório (1) | 0 |
| 7 | 1 | 1 | Sem laboratório (1) | 0 |
| 8 | 1 | 1 | GOAL (1) | 0 |
| 9 | 1 | 1 | Sem laboratório (1) | 0 |
| 10 | 1 | 1 | XR4GOOD (1) | 0 |
| 11 | 1 | 1 | Sem laboratório (1) | 0 |
| 12 | 1 | 1 | Sem laboratório (1) | 0 |
| 13 | 1 | 1 | GOAL (1) | 0 |


Modularidade: **0.202** — modularidade clássica (resolução 1) calculada com `weight_frac`; mede o quanto a divisão em comunidades é melhor que o acaso (valores > 0,3 indicam estrutura comunitária clara)

Poda: não aplicada na rede apenas_decom (0 folhas externas).

Estabilidade entre sementes:
| métrica | valor |
| --- | --- |
| resolução | 0.75 |
| nº de sementes | 50 |
| melhor semente | 0 |
| modularidade média entre sementes | 0.2017 |
| desvio-padrão da modularidade | 0.0000 |
| qualidade RBConfiguration da melhor partição | 135.6825 |
| comunidades (mín.) | 14 |
| comunidades (mediana) | 14 |
| comunidades (máx.) | 14 |
| ARI médio entre sementes | 1.0000 |
| folhas externas podadas | 0 |


Sensibilidade à resolução (critério interno; ARI/NMI contra laboratórios são apenas análise de sensibilidade):
| resolucao | comunidades | maior_comunidade | comunidades_unitarias | modularidade | modularidade_media | modularidade_desvio | ari_sementes | ari_labs | nmi_labs | n_docentes_labs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.5000 | 13 | 11 | 9 | 0.1949 | 0.1949 | 0.0000 | 1.0000 | 0.6059 | 0.7334 | 25 |
| 0.7500 | 14 | 11 | 9 | 0.2017 | 0.2017 | 0.0000 | 1.0000 | 0.7013 | 0.7988 | 25 |
| 1.0000 | 14 | 11 | 9 | 0.2106 | 0.2117 | 0.0004 | 0.9582 | 0.6489 | 0.7502 | 25 |
| 1.5000 | 15 | 9 | 10 | 0.1956 | 0.1956 | 0.0000 | 1.0000 | 0.5770 | 0.7348 | 25 |
| 2.0000 | 17 | 5 | 11 | 0.1675 | 0.1679 | 0.0008 | 0.9390 | 0.2753 | 0.6815 | 25 |


Validação contra laboratórios: ARI = **0.701**, NMI = **0.799** (25 docentes com laboratório mapeado, 8 laboratórios, 8 comunidades entre eles). Esses valores não foram usados para escolher a resolução.

Membros de cada comunidade:
- **[0]** (11) ['Carlos Henrique Gomes Ferreira', 'Eduardo José da Silva Luz', 'Gladston Juliano Prates Moreira', 'Guillermo Cámara Chávez', 'Ivair Ramos Silva', 'Jadson Castro Gertrudes', 'Pedro Henrique Lopes Silva', 'Rafael Alves Bonfim de Queiroz', 'Rodrigo César Pedrosa Silva', 'Valéria de Carvalho Santos', 'Vander Luis de Souza Freitas']
- **[1]** (6) ['Andrea Gomes Campos', 'Carlos Frederico M. C. Cavalcanti', 'Reinaldo Silva Fortes', 'Ricardo Augusto Rabelo Oliveira', 'Rodrigo Geraldo Ribeiro', 'Saul Emanuel Delabrida Silva']
- **[2]** (3) ['Joubert de Castro Lima', 'Marco Antonio Moreira de Carvalho', 'Tiago Garcia de Senna Carneiro']
- **[4]** (2) ['Anderson Almeida Ferreira', 'Guilherme Tavares de Assis']
- **[3]** (2) ['Daniel Ludovico Guidoni', 'Fernanda Sumika Hojo de Souza']
- **[5]** (1) ['Luiz Carlos Bambirra Torres']
- **[6]** (1) ['Euler Horta Marinho']
- **[7]** (1) ['Racyus Delano Garcia Pacífico']
- **[8]** (1) ['Pablo Luiz Araújo Munhoz']
- **[9]** (1) ['Gustavo Peixoto Silva']
- **[10]** (1) ['Aline Norberta de Brito']
- **[11]** (1) ['Fernando Cortez Sica']
- **[12]** (1) ['José Romildo Malaquias']
- **[13]** (1) ['Puca Huachi Vaz Penna']

### Rede **apenas_ufop** — 526 nós, 910 arestas

Parâmetros: resolução **1.0**, **50 sementes** (0..49), peso **`weight_frac`**, poda de folhas externas: **sim**. A resolução 1,0 teve a maior pontuação pelo critério interno; nenhuma outra se destacou. Laboratórios não entraram na escolha.
| comunidade | tamanho | prof_decom | labs | peso_interno |
| --- | --- | --- | --- | --- |
| 1 | 161 | 4 | XR4GOOD (2), iMobilis (1), KyptoLab (1) | 791 |
| 0 | 134 | 9 | CSI Lab (7), Sem laboratório (2) | 646 |
| 2 | 63 | 4 | GAID (2), XR4GOOD (2) | 173 |
| 3 | 55 | 3 | Sem laboratório (1), GOAL (1), TerraLAB (1) | 138 |
| 5 | 40 | 5 | Sem laboratório (2), GOAL (2), LCAD (1) | 108 |
| 7 | 39 | 2 | CSI Lab (1), Sem laboratório (1) | 83 |
| 4 | 19 | 2 | LCAD (2) | 226 |
| 6 | 12 | 1 | CSI Lab (1) | 57 |
| 8 | 1 | 1 | XR4GOOD (1) | 0 |
| 9 | 1 | 1 | Sem laboratório (1) | 0 |
| 10 | 1 | 1 | Sem laboratório (1) | 0 |


Modularidade: **0.478** — modularidade clássica (resolução 1) calculada com `weight_frac`; mede o quanto a divisão em comunidades é melhor que o acaso (valores > 0,3 indicam estrutura comunitária clara)

Poda: 308 nós não docentes de grau 1 foram removidos antes do Leiden e devolvidos à comunidade do único vizinho. Modularidade e nº de comunidades vêm da partição do grafo podado; os tamanhos acima são do grafo completo.

Estabilidade entre sementes:
| métrica | valor |
| --- | --- |
| resolução | 1 |
| nº de sementes | 50 |
| melhor semente | 0 |
| modularidade média entre sementes | 0.4798 |
| desvio-padrão da modularidade | 0.0010 |
| qualidade RBConfiguration da melhor partição | 703.5438 |
| comunidades (mín.) | 11 |
| comunidades (mediana) | 11 |
| comunidades (máx.) | 11 |
| ARI médio entre sementes | 0.9922 |
| folhas externas podadas | 308 |


Sensibilidade à resolução (critério interno; ARI/NMI contra laboratórios são apenas análise de sensibilidade):
| resolucao | comunidades | maior_comunidade | comunidades_unitarias | modularidade | modularidade_media | modularidade_desvio | ari_sementes | ari_labs | nmi_labs | n_docentes_labs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.5000 | 9 | 199 | 3 | 0.4718 | 0.4722 | 0.0015 | 0.9800 |  |  |  |
| 0.7500 | 10 | 167 | 3 | 0.4780 | 0.4765 | 0.0031 | 0.9724 |  |  |  |
| 1.0000 | 11 | 161 | 3 | 0.4783 | 0.4798 | 0.0010 | 0.9922 |  |  |  |
| 1.5000 | 14 | 114 | 3 | 0.4382 | 0.4388 | 0.0035 | 0.9520 |  |  |  |
| 2.0000 | 15 | 81 | 3 | 0.4159 | 0.4159 | 0.0000 | 1.0000 |  |  |  |


Membros de cada comunidade:
- **[1]** (161) ['A. C. Vitalino', 'A. M. A. Faria', 'A.M. Tannure', 'Adrielle C. Santana', 'Adriene Santanna', 'Ailton Sávio Sacramento Júnior', 'Alan Araújo Freitas', 'Alessandra Hermógenes Gomes Tobias', 'Ana Claudia Zaneti Pereira', 'Anderson Vieira Machado', 'Andrea G. Campos', 'Andrea Gomes Campos', 'André S Duarte', 'André Schneider Guimarães Montresor Pimenta', 'Arilton Junior De Aguilar Nunes', 'Arthur Nascimento Assunção', 'Breno Keller', 'Bruce Hunter Thomas', 'Bruno Arantes Dias', 'Bruno Hideki Adachi', 'Bruno N. Coelho', 'Bruno Peres Klafke', 'C. Cuba', 'Caio S. Costa', 'Carlos A. L. Mion', 'Carlos Frederico M. C. Cavalcanti', 'Charles Tim Batista Garrocho', 'Christianne Câmara Lopes Albuquerque Miranda', 'Cleidiane Souza Da Costa', 'Cláudia Karina Barbosa de Vasconcelos', 'Cláudia Martins Carneiro', 'Cláudio Batista Vieira', 'Célio Márcio Soares Ferreira', 'Cíntia Rita Soares de Freitas', 'Daniel Rodrigues Ericeira', 'Daniela C. Terra', 'Danilo César S. Soares', 'Danniel H. Ribeiro', 'David Jose Sena', 'Douglas Isidoro', 'Débora L. M. Barbosa', 'Débora N. Diniz', 'Eduardo Luz', 'Elisângela Fátima de Oliveira', 'Emerson Klippel', 'Fabrício Aparecido dos Santos', 'Fagner de O. Bernardo', 'Felipe Pinheiro Teixeira', 'Fernanda M. Ribeiro', 'Fernando A.M. Silva', 'Fernando Augusto Medeiros Silva', 'Filipe Nunes Ribeiro', 'Flávia Paulucci Cianga Silvas', 'Flávio H. D. Araújo', 'Flávio Wellb Cardoso', 'Frederico Luiz Martins de Sousa', 'Fábio Oliveira de Paula', 'Gabriel Henrique M. Rocha', 'Gabriel M. S. Ferreira', 'Gabriel Marino Ferreira', 'Geovani L. Martins', 'Gilberto Domingues de Resende', 'Giovana Ribeiro Ferreira', 'Gislayne Elisana Gonçalves', 'Gladston Moreira', 'Glauco Ferreira Gazel Yared', 'Guilherme G. Netto', 'Gustavo Pessin', 'Haroldo Santos Gambini', 'Iago Izidório Lacerda', 'Jean Carlo Mendes', 'Jeová Farias Rocha Neto', 'Johnnatan Messias', 'Jonathan C. F. da Silva', 'Jonathan F. da Silva', 'Jonathan Felipe Da Silva', 'Jorge G. Pires', 'João Pedro Lonczynski', 'João Silva', 'João Victor Jardim', 'Júlia Gonzaga', 'Karine Nogueira Oliveira', 'Koda Gabriel Faria Melo', 'Lamarck F. da Silva', 'Larissa M. Fraga', 'Laura Coura', 'Lucas Ademar Freitas', 'Lucas C. Cardoso', 'Lucas Cedro de Lima', 'Lucas Schmidt', 'Lucas Vicente', 'Luiz Guilherme Menezes Barata', 'Mariana M Silva', 'Mariana Resende', 'Mariana T. Rezende', 'Marina Henriques Mendes', 'Mateus Batista', 'Mateus Coelho Silva', 'Mateus Nazário Coelho', 'Mauricio J. Silva', 'Maurício José da Silva', 'Melissa Fabíola Siqueira', 'Michele Aparecida Salvador', 'Mirela de Castro Santos', 'Muhammad Ahsan', 'Natália F. de C. Meira', 'Noemi Honorato', 'Nívia Carolina Nogueira de Paiva', 'Otávio Alves Gomes', 'Patrick B. N. Alvim', 'Paula Cintra Fernandes', 'Paulo H. C. Oliveira', 'Paulo Henrique Mariano', 'Pedro Igor de Souza Malaquias', 'Pedro Silva', 'Rafael Ehrich Pontes Ferreira', 'Rafael Vitor', 'Raniere Silva', 'Regivaldo Carvalho', 'Renata R. e R. Oliveira', 'Ricardo A. R. Campos', 'Ricardo Augusto Rabelo Oliveira', 'Ricardo Augusto Rabelo Oliveira', 'Ricardo C. Câmara de M. Santos', 'Ricardo Creonte Camara de Meira Santos', 'Ricardo Câmara de M. Santos', 'Ricardo Luíz Mendonça de Souza', 'Ricardo Pagoto Marinho', 'Ricardo Rabelo', 'Ricardo Serras Santos', 'Richardson Nascimento', 'Roberta Glass', 'Robson Santiago Viol', 'Rodolfo Labiapari Mansur Guimarães', 'Rodrigo Fernando Bianchi', 'Rodrigo José de Paiva', 'Rodrigo Lucas Santos', 'Rodrigo Pereira dos Santos', 'Romuel F. Machado', 'Samuel Anjos', 'Saul Emanuel Delabrida Silva', 'Silvio Leite', 'Sirlene Peixoto', 'Sérvio Pontes Ribeiro', 'Taynan Roger Silva', 'Taynara Gonçalves', 'Theo Lins', 'Thiago D’Angelo', 'Thiago Maria', 'Thiago Nicoli de Abreu', 'Thiago Schimitberger', 'Tomás Henrique Coelho e Silva', 'Urbano Botrel Menegato', 'Vicente J. P. Amorim', 'Vicente Jose Peixoto Amorim', 'Victor Ferreira Alvarenga', 'Vitória Maria S. Bispo', 'Wagner Aparecido de Oliveira', 'Wendel Coura‐Vital', 'Álvaro R. Pereira Jr.', 'Álvaro Rodrigues Pereira Júnior']
- **[0]** (134) ['Ademir Rafael Marques Guedes', 'Adriano de Oliveira Andrade', 'Alan Kardek Rêgo Segundo', 'Alex Júnior Guimarães', 'Allan Erlikhman Medeiros Santos', 'Alvaro Gaurda', 'Amanda Szekir de Oliveira', 'Anandra Santos Ribeiro de Oliveira', 'Anderson Luis Cavalcanti Sales', 'Anderson Ribeiro Duarte', 'Andressa O. Souza', 'André Luiz Carvalho Ottoni', 'Arthur Negrão', 'Artur B. Torres', 'Augusto Ferreira Guilarducci', 'Caio Bernardo Gomes', 'Carlos E. S. Oliveira', 'David Menotti', 'Dayse Garcia Miranda', 'Deborah Caroline Rodrigues Oliveira', 'Dionatan W. R. Oliveira', 'Dênis Oliveira', 'Dênis Ricardo Xavier de Oliveira', 'Ederson N. F. G. Júnior', 'Eduardo J. S. Luz', 'Eduardo José da Silva Luz', 'Eduardo Luz', 'Edwin Jonathan Escobedo Cárdenas', 'Elizabeth Fialho Wanner', 'Felipe O. Mota', 'Fernanda Faria Silva', 'Fernanda Lays Oliveira Ribeiro da Silva', 'Fernando Henrique Oliveira Duarte', 'Fernando L P de\xa0Oliveira', 'Fernando Luiz Pereira de Oliveira', 'Filipe Ramos', 'Francisca Diana Ferreira Viana', 'Francisco Felix De Souza Neto', 'Francisco José dos Santos Diniz', 'Gabriel F Costa', 'Gabriel Lima de Souza', 'Gean Carlos Feliciano de Almeida', 'George Luiz Lins Machado-Coelho', 'Geraldo Sarquis Dias', 'Giacomo Figueredo', 'Gladston J. P. Moreira', 'Gladston Juliano Prates Moreira', 'Graziela Dutra Rocha Gouvêa', 'Graziela S. Araújo', 'Guilherme A. L. Silva', 'Guilherme Augusto Lopes Silva', 'Guilherme Silva', 'Guilherme Silva', 'Guillermo Cámara Chávez', 'Gustavo Paulinelli Guimarães', 'Heitor Augusto de Novais', 'Hugo Eduardo Ziviani', 'Héder Carlos de Oliveira', 'Hélio Pedrini', 'Icaro Luiz Lage Vasconcelos', 'Igor Rodrigues de Almeida', 'Iuri da Silva Diniz', 'Ivair Ramos Silva', 'Jadson Castro Gertrudes', 'Jadson Castro Gertrudes', 'José Matheus Vieira Matos', 'João Gabriel Fernandes Zenóbio', 'João Paulo Reis Alvarenga', 'João Silva', 'Júlia Beatriz A. Teixeira', 'Larissa Silva', 'Lauro Ângelo Gonçalves de Moraes', 'Leonardo Bacelar Lima Santos', 'Leonardo Bombonato', 'Lourdes Ramírez Cerna', 'Lucas Caixeta', 'Lucas Moreira Ribeiro', 'Lucas Pereira', 'Luiz Henrique de Campos Merschmann', 'Luís Gustavo de Oliveira Miranda', 'Lívia Rodrigues Tomás', 'Marco A. A. Silva', 'Marco Aurélio Xavier Pinto', 'Marcos F. Pontes', 'Marcus Almeida', 'Marcus Vinicius Teixeira de Almeida', 'Maria Luiza A. B. de Gusmão', 'Mariana Mota', 'Mariana R.F. Mota', 'Matheus Vieira', 'Matheus de Moraes Gonçalves Correia', 'Paulo Felipe Possa Parreira', 'Pedro Castro', 'Pedro H. L. Silva', 'Pedro H. Silva', 'Pedro Henrique Correia Bezerra Silva', 'Pedro Henrique Lopes Silva', 'Pedro Henrique Lopes Silva', 'Pedro Henrique Mourão Silva', 'Pedro Henrique Rabelo Leão de Oliveira', 'Pedro Silva', 'Pedro Silva', 'Pedro Silva', 'Racyus Delano Garcia Pacífico', 'Rafael Baeta', 'Rafael F. Oliveira', 'Raimundo Marques do Nascimento Neto', 'Ray da Silva Basilio', 'Reinaldo Clemente Fortes', 'Rensso Mora-Colque', 'Rodrigo César Pedrosa Silva', 'Rodrigo Silva', 'Roger C.N. Ngassi', 'Roger Corneille Ndjeumou Ngassi', 'S. L. J. L. Tinoco', 'Samira Santos da Silva', 'Sammuel Ramos Silva', 'Tatiana Barreto dos Santos', 'Thiago C. Cecote', 'Thiago Fontes Santos', 'Thiago Schons', 'Valéria Carvalho', 'Valéria Silva dos Santos', 'Valéria de Carvalho Santos', 'Vander L. de S. Freitas', 'Vander Luis de Souza Freitas', 'Victoria Delgado', 'Vincius B. M. Barros', 'Vinicius Silveira Bastos', 'Vinícius Andrade Queiroz', 'Vinícius Augusto Reis Almeida', 'Vitor N. Coelho', 'Wilson M. Lopes', 'Álvaro Guarda']
- **[2]** (63) ['Alberto H. F. Laender', 'Anderson Almeida Ferreira', 'Andrea Campos', 'Andrey Braga de Lima', 'André Pimenta', 'Andréa Iabrudi Tavares', 'Ariel Agne Da Silveira', 'Brayan Neves', 'Bráulio M. Veloso', 'Cibele Oliveira Ferreira', 'Daiane Leandro De Oliveira', 'Daniel José Chaves Ferreira', 'Dayanne G. Coelho', 'Eduardo Henke', 'Elton Jose Da Silva', 'Elton M. Cardoso', 'Emília Alves de Souza', 'Felipe Magalhães', 'Felipe Sasdelli', 'Fernanda Luíza de Sousa', 'Fernando Euzebio Zimerman', 'Gabriel Resende Gonçalves', 'Guilherme Augusto Anício Drummond do Nascimento', 'Guilherme Daher', 'Guilherme T. de Assis', 'Guilherme Tavares de Assis', 'Italo Almeida Aguiar', 'Jadson Castro', 'Jeferson A. do Patrocínio', 'João Paulo Prata Costa', 'Karla A. de S. Joriatti', 'Laura Lima Dias', 'Laís Soares Caldeira', 'Leandro L. M. da Silva', 'Leandro Neiva Lopes Figueiredo', 'Loham Santos da Silva', 'Luan Soares de Souza', 'Luciano V. B. Espiridião', 'Lucília Figueiredo', 'Luiz H. Carvalho', 'Luís Antônio Coutrim dos Santos', 'Marcos André Gonçalves', 'Marcos Geraldo Braga Emiliano', 'Mateus do Carmo Eleto Hamade', 'Matheus Gonçalves', 'Maycon Amaro', 'Natália Caroline de Oliveira Rodrigues', 'Palloma S. S. Brito', 'Pedro Colares', 'Pedro Henrique Lopes Silva', 'Reinaldo Silva Fortes', 'Rodrigo Augusto Ricco', 'Rodrigo Geraldo Ribeiro', 'Saul Silva', 'Taiana M. Zenha', 'Tales Mota Machado', 'Tarsys Fonseca Franca', 'Thales Antônio Delfino', 'Thiago Ayolphi Liuth', 'Victor Gonçalves Lima', 'Vivyann F. Cedraz', 'Vítor Mangaravite', 'Ítalo M. Pereira']
- **[3]** (55) ['Adriano Neves de Paula e Souza', 'Andre Luiz Barroso Almeida', 'André Fonseca Amâncio', 'André Luís Barroso Almeida', 'Angélica Aparecida Moreira', 'Antônio José C. Rodrigues', 'Antônio José da Cunha Rodrigues', 'Camila Carriao Machado Garcia', 'Gabriel Carvalho Domingos da Conceição', 'Gabriel Machado', 'Gabriel Natã de Souza Fernandes', 'Gislaine Fongaro', 'Guilherme Aparecido Gregorio', 'Guilherme Souza Monteiro', 'Gustavo Silva Paiva', 'Haroldo Gambini Santos', 'Igor Muzetti Pereira', 'Janniele A. Soares', 'José Estevão Eugênio de Resende', 'José Francisco V. Rezende', 'Joubert Castro Lima', 'Joubert de Castro Lima', 'João Tácio C. Silva', 'Júnior Rhis Lima', 'Leandro Márcio Moreira', 'Leandro Silva', 'Leonardo C.R. Soares', 'Leonardo Cabral da Rocha Soares', 'Leonardo de Souza Cimino', 'Lincoln N. Santos', 'Lucas Henrique Moreira Silva', 'Luis H.L. Nascimento', 'Luiz Antônio Fernandez de Salles', 'Marco Antonio Moreira de Carvalho', 'Maria Célia da Silva Lanna', 'Matheus L. Silva', 'Matheus Leonidas Silva', 'Matheus de Oliveira Correia', 'Pablo Rodrigo De Oliveira Silva', 'Paulo Henrique dos Santos', 'Pedro Lucas Damasceno', 'Raian Vargas Maretto', 'Raquel Martins Lana', 'Renata Machado de Assis', 'Rodrigo Reis Pereira', 'Samuel Queiroz Souza Rocha', 'Saulo Cabral Silva', 'Tarick Melo', 'Tarik De Melo e Silva Rocha', 'Tiago França Melo de Lima', 'Tiago Garcia de Senna Carneiro', 'Vínicius Gandra Martins Santos', 'Washington Sena de Franca Silva', 'Érica Barbosa Felestrino', 'Érika Fidêncio']
- **[5]** (40) ['Afrânio de Castro Souza', 'Agnaldo J. Rocha Reis', 'Alexandre Altamir Moreira', 'Allexandre Fortes da Silva Reis', 'André L. S. Souza', 'André Luyde da Silva Souza', 'Bruno Jhonatan Costa Lima', 'Bárbara Letícia Rodrigues Milagres', 'Carlos Eduardo da Gama Torres', 'Ciro Vianelo', 'Danielle Emely de Souza Almeida', 'Eduardo de Oliveira Ferreira', 'Felipe Lopes Vieira Vasconcelos', 'Fernando Cortez Sica', 'Gustavo Peixoto Silva', 'Harrison de Lana Araújo e Silva', 'Jonatas B. C. Chagas', 'Jordi Alves Reinsma', 'Jéssica Natália Miranda Paiva', 'Júlia Cária de Freitas', 'Kemuel Marvila', 'Luiz Satoru Ochi', 'Manoel Stilpen', 'Marcelo Edivan', 'Marcone Jamilson Freitas Souza', 'Matheus Nohra Haddad', 'Otávio Augusto Souza Rosa', 'P.A.S. Gonçalves', 'Pablo Luiz Araújo Munhoz', 'Patrick Moreira Rosa', 'Pedro A. Euzébio', 'Puca Huachi Vaz Penna', 'Rafael Alves Bonfim de Queiroz', 'Rafael Coelho Monte Alto', 'Raphael Felipe de Carvalho Prates', 'Sélio Guilherme da Silva Filho', 'Thiago Giachetto De Araujo', 'Túlio A. M. Toffolo', 'Victor Hugo Vidigal Corrêa', 'Victor Teixeira de Melo Mayrink']
- **[7]** (39) ['Alexandre Magno Sousa', 'Alexssander F. Cândido', 'Aline Martins Dias', 'Alvaro B. Cunha', 'Bruno P. Santos', 'Carlos H. G. Ferreira', 'Carlos Henrique Gomes Ferreira', 'Daniel M. Prates', 'Diego S. N. dos Santos', 'Diego Sanches Nere dos Santos', 'Eduardo S. Ribeiro', 'Filipe Moura', 'Francisco Figueiredo Vasconcelos', 'Geovana S. Oliveira', 'Geovana S. de Oliveira', 'Gilda Aparecida de Assis', 'Guilherme O. Santos', 'Guilherme S. Patrício', 'Helen C. S. C. Lima', 'Jamisson J. Júnior', 'Jessica Costa', 'Jose Martins da Rosa', 'João Pedro Lobo', 'João Victor Evaristo Mendanha', 'Jussara Marques Almeida', 'Jéssica Rafaela Da Costa', 'Lucas A. Camelo', 'Luis Fonseca', 'Luisa Laura Linhares', 'Luiz Carlos Bambirra Torres', 'Marco Túlio M. Madeira', 'Marcos Paulo de Oliveira Pereira', 'Matheus F. C. Barros', 'Matheus S. Azevedo', 'Ramon Lopes', 'Renan Saldanha Linhares', 'Richardy R. Tanure', 'Ronan  Silva Ferreira', 'Samuel S. Gomes']
- **[4]** (19) ['Alejandro Martins de Freitas', 'Alex Vitorino', 'André L. L. Aquino', 'Antônio A. F. Loureiro', 'Bárbara R. Mateus', 'Carlos A. F. Teodoro', 'Cristiano M. Silva', 'Daniel Bortot de Salles', 'Daniel Ludovico Guidoni', 'Fernanda Sumika Hojo de Souza', 'João Pedro Silva Bicalho', 'Leandro  Aparecido Villas', 'Lucas Diniz Silva', 'Lucas F. M. da Silva', 'Muhammad Ahsan', 'Neivaldo I. Matos Filho', 'Paola Brustolini', 'Pedro Dutra Drummond', 'Rui Augusto Drumond Mendonça']
- **[6]** (12) ['Alan Robert Resende de Freitas', 'Emerson Filipino Coelho', 'Francisco Zacaron Werneck', 'Frederico Gadelha Guimarães', 'Gabriel Bicalho Ferreira', 'Josemar Coelho Felix', 'Marcel Chacon Gonçalves', 'Rodolfo Ayala Lopes', 'Rodrigo César Pedrosa Silva', 'Sammuel Ramos da Silva', 'Thomás Gouvêa', 'Vanessa Miranda Oliveira']
- **[8]** (1) ['Aline Norberta de Brito']
- **[9]** (1) ['Euler Horta Marinho']
- **[10]** (1) ['José Romildo Malaquias']

### Rede **todas** — 1986 nós, 2549 arestas

Parâmetros: resolução **0.75**, **50 sementes** (0..49), peso **`weight_frac`**, poda de folhas externas: **sim**. Resolução escolhida pelo critério interno (modularidade + estabilidade entre sementes); ganho sobre 1,0 = 0.515. Laboratórios não entraram nessa escolha.
| comunidade | tamanho | prof_decom | labs | peso_interno |
| --- | --- | --- | --- | --- |
| 0 | 497 | 6 | XR4GOOD (4), iMobilis (1), KyptoLab (1) | 1529 |
| 1 | 462 | 8 | CSI Lab (7), LCAD (1) | 1237 |
| 3 | 273 | 8 | Sem laboratório (3), GOAL (3), XR4GOOD (1), TerraLAB (1) | 592 |
| 4 | 203 | 3 | GAID (2), CSI Lab (1) | 466 |
| 2 | 191 | 2 | LCAD (2) | 805 |
| 5 | 142 | 2 | CSI Lab (1), Sem laboratório (1) | 241 |
| 7 | 88 | 1 | Sem laboratório (1) | 220 |
| 6 | 75 | 1 | Sem laboratório (1) | 169 |
| 8 | 53 | 1 | Sem laboratório (1) | 118 |
| 9 | 2 | 1 | Sem laboratório (1) | 1 |


Modularidade: **0.542** — modularidade clássica (resolução 1) calculada com `weight_frac`; mede o quanto a divisão em comunidades é melhor que o acaso (valores > 0,3 indicam estrutura comunitária clara)

Poda: 1631 nós não docentes de grau 1 foram removidos antes do Leiden e devolvidos à comunidade do único vizinho. Modularidade e nº de comunidades vêm da partição do grafo podado; os tamanhos acima são do grafo completo.

Estabilidade entre sementes:
| métrica | valor |
| --- | --- |
| resolução | 0.75 |
| nº de sementes | 50 |
| melhor semente | 2 |
| modularidade média entre sementes | 0.5427 |
| desvio-padrão da modularidade | 0.0008 |
| qualidade RBConfiguration da melhor partição | 1155.6382 |
| comunidades (mín.) | 9 |
| comunidades (mediana) | 10 |
| comunidades (máx.) | 10 |
| ARI médio entre sementes | 0.9840 |
| folhas externas podadas | 1631 |


Sensibilidade à resolução (critério interno; ARI/NMI contra laboratórios são apenas análise de sensibilidade):
| resolucao | comunidades | maior_comunidade | comunidades_unitarias | modularidade | modularidade_media | modularidade_desvio | ari_sementes | ari_labs | nmi_labs | n_docentes_labs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.5000 | 8 | 670 | 0 | 0.5423 | 0.5427 | 0.0008 | 0.9836 |  |  |  |
| 0.7500 | 10 | 497 | 0 | 0.5422 | 0.5427 | 0.0008 | 0.9840 |  |  |  |
| 1.0000 | 13 | 449 | 0 | 0.5320 | 0.5299 | 0.0019 | 0.9269 |  |  |  |
| 1.5000 | 15 | 282 | 0 | 0.5079 | 0.5084 | 0.0032 | 0.9425 |  |  |  |
| 2.0000 | 15 | 261 | 0 | 0.5013 | 0.5013 | 0.0000 | 1.0000 |  |  |  |


Membros de cada comunidade:
- **[0]** (497) ['A Neto', 'A. C. Vitalino', 'A. M. A. Faria', 'A.M. Tannure', 'Aamir Ahmad', 'Adelaine Gelain', 'Adilson Jorge dos Santos', 'Adriano C. Lisboa', 'Adrielle C. Santana', 'Adrielle Carvalho Santana', 'Adriene Santanna', 'Advait Abhay Dixit', 'Aiganym Soltiyeva', 'Ailton Sávio Sacramento Júnior', 'Alan Araújo Freitas', 'Alan Erse', 'Alan M. Braga', 'Alceu de Souza Brito', 'Alejandro C. Frery', 'Alejandro Serrano', 'Alessandra Hermógenes Gomes Tobias', 'Alessandro de Lima Bicho', 'Alexandre Calado', 'Aline das Graças Souza', 'Alinne C. Corrêa Souza', 'Amilton Sinátora', 'Amir Harati', 'Ana Claudia Zaneti Pereira', 'Anderson Vieira Machado', 'Andrea Campos', 'Andrea G. Campos', 'Andrea Gomes Campos', 'Andrei de Almeida Sampaio Braga', 'Andreia Malucelli', 'Andrew Peter Bradley', 'Andrey Braga de Lima', 'André Pimenta', 'André Pimenta Freire', 'André Rauber Du Bois', 'André S Duarte', 'André Schneider Guimarães Montresor Pimenta', 'André Siqueira Ruela', 'Antonio Liotta', 'Antônio J. F. Carvalho', 'Antônio Otávio Fernandes', 'Anísio Mendes Lacerda', 'Ariel Agne Da Silveira', 'Arilton Junior De Aguilar Nunes', 'Arthur Nascimento Assunção', 'Beichuan Zhang', 'Bernardo R. A. Neves', 'Beta Ziliani', 'Breno Campos Ferreira Guimarães', 'Breno Henrique Felisberto', 'Breno Keller', 'Bruce Hunter Thomas', 'Bruno Arantes Dias', 'Bruno Henrique Groenner Barbosa', 'Bruno Hideki Adachi', 'Bruno N. Coelho', 'Bruno Peres Klafke', 'Bruno Schafaschek', 'C. Cuba', 'Caio S. Costa', 'Camille Schmal dos Santos', 'Carla A. D. M. Delgado', 'Carlos A. L. Mion', 'Carlos Bruckner', 'Carlos Camarão', 'Carlos Eduardo Silva Volpato', 'Carlos Frederico M. C. Cavalcanti', 'Charles Tim Batista Garrocho', 'Christian Duret', 'Christian Jacquenet', 'Christianne Câmara Lopes Albuquerque Miranda', 'Christina DeBianchi', 'Cibele Nunes Cabral', 'Claudionor Coelho', 'Cleidiane Souza Da Costa', 'Cláudia Karina Barbosa de Vasconcelos', 'Cláudia Martins Carneiro', 'Cláudio Batista Vieira', 'Cristiano Damiani Vasconcellos', 'Célio Márcio Soares Ferreira', 'Cíntia Ourique Monticelli', 'Cíntia Rita Soares de Freitas', 'D. Goderis', 'D.C. da Silva', 'Dan Massey', 'Dan Pei', 'Daniel F. Massey', 'Daniel Freitas Pereira', 'Daniel Prata Leite Borges', 'Daniel Rodrigues Ericeira', 'Daniel S. Ferreira', 'Daniel Xavier de Sousa', 'Daniela C. Terra', 'Daniela Mayumi Ushizima', 'Danilo César S. Soares', 'Danniel H. Ribeiro', 'Danny McPherson', 'Dave Matthews', 'Davi Cauassa Leão', 'Davi da Silva', 'David Jose Sena', 'David P. Griffin', 'David T S Lin', 'Dayanne G. Coelho', 'Devanir Caetano Filho', 'Diego Luiz Teixeira Boava', 'Dimitris Giannakopoulos', 'Dmitriy Morozov', 'Douglas Isidoro', 'Douglas Kosvoski', 'Dânia Emi Hamassaki‐Britto', 'Débora L. M. Barbosa', 'Débora Maria Barroso Paiva', 'Débora N. Diniz', 'Débora Torres', 'E Branco Ribeiro', 'E. Wes Bethel', 'E. Wes Bethel', 'E.G.D. Barros', 'Edson Damasceno Carvalho', 'Eduardo Filgueiras Damasceno', 'Eduardo Henke', 'Eduardo Lucio Lasmar', 'Eduardo Luz', 'Eduardo Sarquis Soares', 'Eduardo Velho', 'Eleni Mykoniati', 'Elineide Santos', 'Elisângela Aparecida de Oliveira', 'Elisângela Fátima de Oliveira', 'Elisângela Silva Pinto', 'Elizabeth E. Shriberg', 'Elton M. Cardoso', 'Emerson Klippel', 'Escola Nacional de Saúde Pública', 'Ewerton Cappelatti', 'F ́Abio Oliveira De Paula', 'F.N.S. Medeiros', 'Fabrício Aparecido dos Santos', 'Fabrício Benevenuto', 'Fagner de O. Bernardo', 'Fatima N. Sombra de Sombra', 'Felipe Magalhães', 'Felipe Pinheiro Teixeira', 'Felipe Portella Teixeira', 'Felipe Ribeiro de Souza', 'Felipe Sasdelli', 'Felippe J. Pavinatto', 'Fernanda M. Ribeiro', 'Fernanda Maria Felício Macedo', 'Fernando A.M. Silva', 'Fernando Augusto Medeiros Silva', 'Fernando Augusto Teixeira', 'Fernando Magno Quintão Pereira', 'Filipe Augusto Santos Rocha', 'Filipe Nunes Ribeiro', 'Filipe Pereira', 'Filomena Soares', 'Flávia Paulucci Cianga Silvas', 'Flávio H. D. Araújo', 'Flávio Rocha', 'Flávio Wellb Cardoso', 'Francisco Santos', 'Francisco Viacava', 'Frederico Luiz Martins de Sousa', 'Frederico Luiz Martins de Sousa', 'Fábio Oliveira de Paula', 'Fátima N. S. de Medeiros', 'G. Memenios', 'Gabriel Fortuna', 'Gabriel Gonçalves', 'Gabriel Henrique M. Rocha', 'Gabriel M. S. Ferreira', 'Gabriel Marino Ferreira', 'Gabriela Moreira', 'Gabriela Santos', 'Genilson I. Silva', 'George Pavlou', 'Geovani L. Martins', 'Geraldo L. B. Ramalho', 'Gerson Geraldo H. Cavalheiro', 'Ghassan Hamarneh', 'Gilberto Domingues de Resende', 'Giovana Ribeiro Ferreira', 'Gislayne Elisana Gonçalves', 'Giuliano Benelli', 'Gladston Moreira', 'Glauco Ferreira Gazel Yared', 'Guilherme Augusto Anício Drummond do Nascimento', 'Guilherme Daher', 'Guilherme G. Netto', 'Gunther H. Weber', 'Gustavo Carneiro', 'Gustavo Henrique de Oliveira Fontes', 'Gustavo M. Freitas', 'Gustavo Pessin', 'H. G. E. Hentschel', 'Hamid Asgari', 'Hans Kurt Edmund Liesenberg', 'Haroldo Santos Gambini', 'He Yan', 'Hodara Cristina Nobre Ferreira', 'Hongli Zhang', 'Hugo Machado Falcão', 'Héctor Azpúrua', 'Iago Izidório Lacerda', 'Ilias Andrikopoulos', 'Italo Almeida Aguiar', 'J.A. Hopman', 'Jadson Castro', 'James A. Sethian', 'Javier Ulises Solis Lastra', 'Jean Carlo Mendes', 'Jean-Pierre Garbisu', 'Jeferson A. do Patrocínio', 'Jeová Farias Rocha Neto', 'Jeová Farias Sales Rocha Neto', 'Joel J. P. C. Rodrigues', 'Joelma Choma', 'Johnnatan Messias', 'Jonathan C. F. da Silva', 'Jonathan F. da Silva', 'Jonathan Felipe Da Silva', 'Jonathas Augusto de Oliveira Conceição', 'Jones de Oliveira Albuquerque', 'Jong Han Park', 'Jorge G. Pires', 'Jorge Sá Silva', 'Josué Laguardia', 'José Batista Vieira Filho', 'João Manuel R. S. Tavares', 'João P. S. S. Santos', 'João Pedro Lonczynski', 'João Silva', 'João Victor Jardim', 'Juho Hamari', 'Juliana Baptista dos Santos França', 'Jun Bi', 'Justino Duarte Santos', 'Júlia Gonzaga', 'K. M. Hopstaken', 'Kael Soares Augusto', 'Karina Girardi Roggia', 'Karine Nogueira Oliveira', 'Karla A. de S. Joriatti', 'Kelson Romulo Teixeira Aires', 'Kevin Burnett', 'Koda Gabriel Faria Melo', 'L. Sacks', 'Lamarck F. da Silva', 'Lan Wang', 'Larissa M. Fraga', 'Laura Coura', 'Leandro F. Estrozi', 'Leandro L. M. da Silva', 'Leandro Silva Galvão de Carvalho', 'Leandro T. C. Melo', 'Leila Cristina Meneghetti', 'Leonardo P. Viana', 'Leonardo Vieira dos Santos Reis', 'Leonidas Georgiadis', 'Leticia Santos Machado', 'Lilian Noronha Nassif', 'Lixia Zhang', 'Lixia Zhang', 'Lixia Zhang', 'Loham Santos da Silva', 'Lucas Ademar Freitas', 'Lucas C. Cardoso', 'Lucas Cedro de Lima', 'Lucas Schmidt', 'Lucas Vicente', 'Luciana Aparecida Martinez Zaina', 'Luciana Bolan Frigo', 'Luciana Mendonça Alves', 'Luciano da Fontoura Costa', 'Lucília Figueiredo', 'Luis Guilherme Uzeda Garcia', 'Luis H. S. Vogado', 'Luiz Felipe Kraus', 'Luiz G. Rios-Filho', 'Luiz Gonzaga Rios Filho', 'Luiz Guilherme Menezes Barata', 'Luiz H. A. Correia', 'Luiz H. Carvalho', 'Luiz Henrique Berti', 'Luiz S. Martins‐Filho', 'Léia Sousa de Sousa', 'M. Ito', 'M.F. Saraiva', 'Madina Alimanova', 'Mallku Soldevila', 'Marcelo Assumpção Pereira-da-Silva', 'Marcelo da Silva Hounsell', 'Marco Minghini', 'Marcos Geraldo Braga Emiliano', 'Marcus Rodrigues de Araújo', 'Marcus Vinicius de Paula', 'Maria Antonia Brovelli', 'Maria Fardous', 'Maria Firdous', 'Mariana M Silva', 'Mariana Resende', 'Mariana T. Rezende', 'Marina Henriques Mendes', 'Marinilce Fagundes dos Santos', 'Mariza A. S. Bigonha', 'Mark Billinghurst', 'Masoud S. Nosrati', 'Mateus Batista', 'Mateus Coelho Silva', 'Mateus Freire Carneiro', 'Mateus Nazário Coelho', 'Mateus Silva', 'Matheus Gonçalves', 'Mathias C. Bellout', 'Mauricio J. Silva', 'Maurício José da Silva', 'Maycon Amaro', 'Maykon Renan Pereira da Silva', 'Melissa Fabíola Siqueira', 'Michelangelo Diligenti', 'Michele Aparecida Salvador', 'Miguel Alfredo Nunes', 'Miguel Angel Miranda', 'Mirela de Castro Santos', 'Mirelli Bianco Montegutti Berti', 'Mohit Lad', 'Monica Martins', 'Muhammad Ahsan', 'Muhammad Ahsan', 'Natasha Valentim', 'Natália Caroline de Oliveira Rodrigues', 'Natália F. de C. Meira', 'Nayze Lucena Sangreman Aldeman', 'Noemi Honorato', 'Nívia Carolina Nogueira de Paiva', 'O. Leeuwenburgh', 'Ole Petter Bjørlykke', 'Osorio Roberto', 'Osvaldo Anibal Rosso', 'Osvaldo Ferreira Alves', 'Otávio Alves Gomes', 'P. Verveer', 'Palloma S. S. Brito', 'Panos Georgatsos', 'Panos Trimintzios', 'Paris Flegkas', 'Parixit Aghera', 'Patrick B. N. Alvim', 'Patrícia A. Jaques', 'Patrícia Moreira Procópio Calazans', 'Paula Cintra Fernandes', 'Paulo H. C. Oliveira', 'Paulo Henrique Mariano', 'Paulo Henrique Torrens', 'Pedro A. S. Leite', 'Pedro Colares', 'Pedro Henrique Lopes Silva', 'Pedro Igor de Souza Malaquias', 'Pedro Santos', 'Pedro Sebastião de Oliveira', 'Pedro Sebastião de Oliveira Lazaroni', 'Pedro Silva', 'Pedro U. Lima', 'Petros Zerfos', 'Pim Van Heuven', 'Piotr Chlebek', 'Qian Li', 'Rafael Ehrich Pontes Ferreira', 'Rafael Moreno', 'Rafael Moreno-Sánchez', 'Rafael Vitor', 'Rafit Izhak-Ratzin', 'Rainer Ronie Pereira', 'Raniere Silva', 'Raquel Oliveira Prates', 'Raquel Prates', 'Regina De Paula', 'Regina de Oliveira Heidrich', 'Regivaldo Carvalho', 'Reinaldo Silva Fortes', 'Remus G. Hanea', 'Renata R. e R. Oliveira', 'Ricardo A. R. Campos', 'Ricardo Alonso dos Santos Nascimento', 'Ricardo Augusto Rabelo Oliveira', 'Ricardo Augusto Rabelo Oliveira', 'Ricardo C. Câmara de M. Santos', 'Ricardo Creonte Camara de Meira Santos', 'Ricardo Creonte Câmara de Meira Santos', 'Ricardo Câmara de M. Santos', 'Ricardo Luíz Mendonça de Souza', 'Ricardo Pagoto Marinho', 'Ricardo Rabelo', 'Ricardo Serras Santos', 'Richard Egan', 'Richardson Nascimento', 'Rita Goreti Amaral', 'Ritermayer Monteiro Teixeira', 'Robert Różański', 'Roberta Glass', 'Roberto Marcondes Cesar Junior', 'Roberto Mendonça Faria', 'Roberto S. Bigonha', 'Robson Santiago Viol', 'Rodolfo Labiapari Mansur Guimarães', 'Rodrigo Augusto Ricco', 'Rodrigo De Melo Souza Veras', 'Rodrigo Fernando Bianchi', 'Rodrigo Geraldo Ribeiro', 'Rodrigo José de Paiva', 'Rodrigo Lucas Santos', 'Rodrigo Oliveira', 'Rodrigo Pereira dos Santos', 'Rodrigo Rafael Villarreal Goulart', 'Romuel F. Machado', 'Romuere Silva', 'Ronaldo dos Santos Rodrigues', 'Rone Ilídio da Silva', 'Régis C. P. Marques', 'Samuel Anjos', 'Samuel da Silva Feitosa', 'Saul Emanuel Delabrida Silva', 'Saul Silva', 'Shane Amante', 'Sheila Reinehr', 'Shen Su', 'Silvio Boss', 'Silvio Leite', 'Silvio Luiz Bragatto Boss', 'Sirio Pinto Menezes Neto', 'Sirlene Peixoto', 'Slawomir P. Szklarz', 'Sofia Pina', 'Songwu Lu', 'Steven Van den Berghe', 'Sérgio de Oliveira', 'Sérvio Pontes Ribeiro', 'Sílvia Amélia Bim', 'Tainá Paiva Pereira', 'Tamer Cavalcante', 'Taynan Roger Silva', 'Taynara Gonçalves', 'Thales Antônio Delfino', 'Theo Lins', 'Thiago Ayolphi Liuth', 'Thiago D’Angelo', 'Thiago Maria', 'Thiago Nicoli de Abreu', 'Thiago Prado de Campos', 'Thiago Schimitberger', 'Tiago Cauassa Leão', 'Ticianne Darin', 'Tomasz Rutowski', 'Tomek Rutowski', 'Tomás Henrique Coelho e Silva', 'Tulio Goulart', 'Túlio Nogueira Bittencourt', 'Urbano Botrel Menegato', 'V. Rios', 'Vamsi Kambhampati', 'Vanessa da Silva da Silveira', 'Varadarajan Seshadri', 'Vicente J. P. Amorim', 'Vicente Jose Peixoto Amorim', 'Victor Ferreira Alvarenga', 'Vids Samanta', 'Vidyut Samanta', 'Vinicius Pereira', 'Vinicius S. Moreira', 'Vinícius Pacheco', 'Virgínia Fernandes Mota', 'Vitória Maria S. Bispo', 'Viviane Ribeiro Pereira', 'Vivyann F. Cedraz', 'Vladimir O. Di Iorio', 'Vânia Vitório', 'Wagner Aparecido de Oliveira', 'Waldir Ribeiro Pires Júnior', 'Walter Willinger', 'Wendel Coura‐Vital', 'Wendell Bento Geraldes', 'Wilk Oliveira', 'Yang Lü', 'Yangyang Wang', 'Ying-Ju Chi', 'Yu Zhang', 'Yu Zhang', "Yves T'Joens", 'Zhi Lu', 'Álvaro R. Pereira Jr.', 'Álvaro Rodrigues Pereira Júnior']
- **[1]** (462) ['A. E. G. Miranda', 'A. M. Ribeiro', 'Adriano de Oliveira Andrade', 'Agnes Stéphanie da Silva', 'Alan Kardek Rêgo Segundo', 'Alberto A. Rosa', 'Albérico B. F. da Silva', 'Alceu S. Britto', 'Aldo Giuntini de Magalhães', 'Alessandro Imparato', 'Alex Júnior Guimarães', 'Alexandre Altamir Moreira', 'Alexandre C. B. Delbem', 'Alexandre C. L. Almeida', 'Alexandre Henrique Silas Souza', 'Alexandre X. Falcão', 'Aline Silva de Miranda', 'Allan Erlikhman Medeiros Santos', 'Allan Erlikhman Medeiros Santos', 'Alvaro Gaurda', 'Alysson A. Pinto', 'Amanda Szekir de Oliveira', 'Amerigo Giordano', 'Ana Carolina Carlos', 'Ana Carolina Padilha Segala', 'Anandra Santos Ribeiro de Oliveira', 'Anderson Castro Soares de Oliveira', 'Anderson Ribeiro Duarte', 'Andressa O. Souza', 'Andrew Gonzaga de Souza', 'André C. P. L. F. de Carvalho', 'André L. F. Cançado', 'André Luis Debiaso Rossi', 'André Luiz Carvalho Ottoni', 'Anna Claudia M. Resende', 'Antonio Castelo', 'Antonio Soares', 'Antônio Lúcio Teixeira', 'Antônio Maria Garcia Tommaselli', 'Arthur Negrão', 'Arthur Zimek', 'Artur B. Torres', 'Augusto Ferreira Guilarducci', 'Augusto Figueiredo', 'Aurelienne A. S. Jorge', 'Barbara Maximino da Fonseca Reis', 'Bernardo Martins Rocha', 'Blanca Rodríguez', 'Brenda Jennifer Sousa Nogueira', 'Bruna da Silva Oliveira', 'Bruno Freischlag', 'Bruno Gouvêa de Barros', 'Caio Bernardo Gomes', 'Caio César de Azevedo', 'Carlisa Silver', 'Carlos Danilo Miranda Regis', 'Carlos E. Marczyk', 'Carlos E. S. Oliveira', 'Caroline Amaral Machado', 'Caroline de Oliveira Nieblas', 'Cassio  Machiaveli Oishi', 'Christopher Augusto Campos', 'Claudio Fabiano Motta Toledo', 'Cleison Daniel Silva', 'Cláudia Regina Lindgren Alves', 'Colin G. Johnson', 'Conrado A. B. Galdino', 'Cristiano Lange', 'Cristiano R. Abel', 'Cristina Rego de Freitas Mendes Jorge', 'Cátia Souza do Nascimento Sepetauskas', 'Dalcimar Casanova', 'Daniel Oliva Sales', 'Daniel Rodrigues Moura', 'Daniela Cerqueira Koppe', 'Daniela Schimitz de Carvalho', 'Danielle C. Silva', 'Danielle Emely de Souza Almeida', 'Danielle Silva', 'Danillo Roberto Pereira', 'Danilo Nogueira Costa', 'David Menotti', 'David R. McCready', 'Debanjan Bhattacharjee', 'Denise Burgarelli', 'Denise Burgarelli Duczmal', 'Denys Santos de Souza', 'Deovaldo Castro Filho', 'Diego Moreira Knobloch', 'Diego Rafael Lucio', 'Diego Silva Melo', 'Dionatan W. R. Oliveira', 'Dulcídia Carlos Guezimane Ernesto', 'Débora Maria Abrantes Costa', 'Débora Rodrigues Siqueira', 'Dênis Oliveira', 'Dênis Ricardo Xavier de Oliveira', 'Eder de Jesus Siqueira', 'Ederson N. F. G. Júnior', 'Edesio Alcobaça', 'Edgard M. Maboudou‐Tchao', 'Eduardo Gontijo Carrano', 'Eduardo Gregório Chamlian', 'Eduardo J. S. Luz', 'Eduardo José da Silva Luz', 'Eduardo Luz', 'Elaine Terezinha Micheli', 'Elbert E. N. Macau', 'Elizabeth Fialho Wanner', 'Elizabeth M. Cherry', 'Emanuel Thiago De Andrade Da Silva', 'Emerson Cotta Bodevan', 'Emerson Joarez da Silva', 'Enzo Bosimini', 'Erika Maria Albuquerque Sousa', 'Ernani Volpe', 'Ernesto A. B. F. Lima', 'Esa Kari Vakkilainen', 'Evandro Dias Gaio', 'Ewelin Wasner Machado da Silva', 'Eyder Rios', 'F.R.B. Cruz', 'Fabiano Luís de Sousa', 'Fabio Rodrigo Grubert', 'Felipe Meneguitti Dias', 'Felipe O. Mota', 'Felipe Álvares', 'Felippe Rocha Lobo De Abreu', 'Fernanda Carolina Camargo', 'Fernanda F. Vaz', 'Fernanda Faria Silva', 'Fernanda Lays Oliveira Ribeiro da Silva', 'Fernando Akira Kurokawa', 'Fernando E. B. Otero', 'Fernando Eduardo Resende Mattioli', 'Fernando Euzebio Zimerman', 'Fernando Henrique Oliveira Duarte', 'Fernando L P de\xa0Oliveira', 'Fernando Luiz Pereira de Oliveira', 'Fernando Luiz Pio dos Santos', 'Fernando Santos Osório', 'Filipe Ramos', 'Flávia C O Magalhães', 'Flávia CO Magalhães', 'Flávia Oliveira Magalhães', 'Flávio de Barros Vidal', 'Francieli Silvéria Oliveira', 'Francisca Diana Ferreira Viana', 'Francisco Carlos Carvalho de Melo', 'Francisco Felix De Souza Neto', 'Francisco José dos Santos Diniz', 'Francisco de Assis Rodrigues dos Anjos', 'Frederico Giffoni de Carvalho Dutra', 'Fábio Prezoto', 'G. Ko', 'Gabriel Corrêa Veríssimo', 'Gabriel Cássia Fortuna', 'Gabriel F Costa', 'Gabriel Lima de Souza', 'Gabriel Porto Oliveira', 'Gean Carlos Feliciano de Almeida', 'Geraldo Sarquis Dias', 'Gertjan Dordmond', 'Giacomo Figueredo', 'Gilmar Ferreira da Silva Filho', 'Gilson Antonio Giraldi', 'Giovana Marques Fargiani', 'Giovanni G. Soares', 'Giseli Aparecida Braz de Lima', 'Giuliano César Silveira', 'Gladston J. P. Moreira', 'Gladston Juliano Prates Moreira', 'Graziela Dutra Rocha Gouvêa', 'Guilherme A. L. Silva', 'Guilherme Augusto Lopes Silva', 'Guilherme Silva', 'Guilherme Silva', 'Gustavo Montes Novaes', 'Gustavo Paulinelli Guimarães', 'Gustavo Taiji Naozuka', 'Gustavo Weber Denardin', 'Gustavo de Macedo Knoll', 'Heitor Augusto de Novais', 'Helder L. C. Grande', 'Helgem de Souza Ribeiro Martins', 'Henrique Laydner', 'Henrique Luis Moreira Monteiro', 'Héder Carlos de Oliveira', 'Hélio Pedrini', 'Icaro Luiz Lage Vasconcelos', 'Igor Boechat Silveira', 'Igor Lima', 'Igor M. Sokolov', 'Igor Pires dos Santos', 'Igor Rodrigues de Almeida', 'Isabella Alves Teixeira de Abreu', 'Isabella Siciliano Montalto', 'Isadora Gonçalves Roque', 'Iuri da Silva Diniz', 'Ivair Ramos Silva', 'Ivan Reinaldo Meneghini', 'Izabelly Carvalho da Costa', 'J. Kamphorst Leal da Silva', 'J. Noetel', 'Jadson Castro Gertrudes', 'Jadson Castro Gertrudes', 'Jeferson Feitosa', 'Jeferson Feitosa Mendes', 'Jefferson Tales Oliva', 'Jessica Domingues Lamosa', 'Jesuliana N. Ulysses', 'Joselito M. Montalban', 'Joshua J. Gagne', 'Josiane Camarotto', 'José Alberto Cuminato', 'José Jerônimo Camata', 'José Matheus Vieira Matos', 'João Fernando Marar', 'João Gabriel Fernandes Zenóbio', 'João Luiz F. Azevedo', 'João Luís Vieira Monteiro de Barros', 'João Paulo Papa', 'João Paulo Reis Alvarenga', 'Judith C. Maro', 'Julia Swart', 'Juliana C. Lacerda', 'Julio C. A. da Silva', 'Jörg Sander', 'Júlia Beatriz A. Teixeira', 'Júlia de Lima Carvalho', 'Karina Marramarco', 'Kayo Lucas', 'Káthia M. Honório', 'L.C.M. de Aquino', 'Larissa Silva', 'Laura Ferreira dos Santos', 'Lauro Ângelo Gonçalves de Moraes', 'Laís Corrêa', 'Laís Ferreira Stahl', 'Leandro Soriano Marcolino', 'Leo Natan Paschoal', 'Leonardo Bacelar Lima Santos', 'Leonardo Cruz de Souza', 'Leonardo Moraes Armesto', 'Leonardo N. Ferreira', 'Leonardo Rodrigues Araújo Xavier Menezes', 'Leonardo Vidal Batista', 'Letícia Bitencourt', 'Li Wang', 'Lingling Li', 'Luan Nascimento da Silva', 'Lucas Arantes Berg', 'Lucas Diego Mota Meneses', 'Lucas Lages Wardil', 'Lucas Miranda Lemos', 'Lucas Moreira Ribeiro', 'Lucas Pereira', 'Lucas Rocha Milani', 'Luciana R. Londe', 'Luciane Calabria', 'Luis Paulo da Silva Barra', 'Luis Uzeda Garcia', 'Luiz Antonio Nicolau Anghinoni', 'Luiz Antonio Zanlorensi Junior', 'Luiz C. M. de Aquino', 'Luiz Cláudio Mesquita de Aquino', 'Luiz Henrique Duczmal', 'Luiz Henrique de Campos Merschmann', 'Luiz S. Oliveira', 'Lutz Schimansky-Geier', 'Luís Antônio Coutrim dos Santos', 'Luís Gustavo de Oliveira Miranda', 'Luís Paquete', 'Lívia Rodrigues Tomás', 'Magda Kimico Kaibara', 'Marcelo Lobosco', 'Marcelo dos Santos', 'Marco Aurélio Xavier Pinto', 'Marcos Antonio Nicolau', 'Marcos F. Pontes', 'Marcos G. Quiles', 'Marcos Magalhães de Souza', 'Marcus Almeida', 'Marcus Vinicius Teixeira de Almeida', 'Maria Eduarda Meireles Conte', 'Maria Luiza A. B. de Gusmão', 'Maria Picoto', 'Mariana Figueiredo Miranda', 'Mariana Mota', 'Mariana R.F. Mota', 'Markus Bär', 'Marsol de Oliveira Sol', 'Martin Kulldorff', 'Mateus Aparecido Clemente', 'Mateus Sá Magalhães Serafim', 'Matheus Guedes Vilas Boas', 'Matheus Vieira', 'Matheus de Moraes Gonçalves Correia', 'Maurício Bolze', 'Maximiliano Ribeiro Guerra', 'Maíra Glória de Freitas Cardoso', 'Mehdi Najafzadeh', 'Michael A. Zaks', 'Michael Kuehni', 'Michele Galli', 'Miguel Antonio Caro Candezano', 'Miguel Cordeiro', 'Millena Figueiredo Miranda', 'Mohammed Elias', 'Murilo Francisco Tomé', 'Máx Sousa de Lima', 'Natalia Pessoa Rocha', 'Natália Berne Pinto', 'Natália Pessoa Rocha', 'Nikollas Junior Barreto', 'Nitis Mukhopadhyay', 'Norou Diawara', 'P. F. Brito', 'P. R. Oviedo', 'Pablo Barcellos', 'Pablo César Rojas Oviedo', 'Pablo J. Blanco', 'Pablo J. Blanco', 'Pablo dos Santos Souza', 'Pantaleo Giannuzzi', 'Patrick Cristian Lima Orihuela', 'Patrícia Fernandes Fontes', 'Patrícia Fonseca de Brito Anjos', 'Patrícia Rufino Oliveira', 'Paula Fernandes', 'Paula Santos Nascimento', 'Paulo Felipe Possa Parreira', 'Pedro A. Euzébio', 'Pedro Augusto Sousa Gonçalves', 'Pedro Castro', 'Pedro H. L. Silva', 'Pedro H. Silva', 'Pedro Henrique Correia Bezerra Silva', 'Pedro Henrique Dias Valle', 'Pedro Henrique Lopes Silva', 'Pedro Henrique Lopes Silva', 'Pedro Henrique Mourão Silva', 'Pedro Henrique Rabelo Leão de Oliveira', 'Pedro Parenti Vianna', 'Pedro Silva', 'Pedro Silva', 'Pedro Silva', 'Pedro Simões', 'Pedro de Paula Vargas', 'Philipe Oliveira Fernandes', 'Pier Luigi Temporelli', 'Pilar Burillo Simões', 'Priscila Vanessa Zabala Capriles Goliatt', 'R. W. dos Santos', 'R.A. Silva', 'R.G. Cuenca', 'Rafael Alves Bonfim de Queiroz', 'Rafael Arantes Oliveira', 'Rafael Baeta', 'Rafael F. Oliveira', 'Rafael G. Cuenca', 'Rafael Gomes Mantovani', 'Rafael Rodrigues Carvalho', 'Rafael Sachetto Oliveira', 'Rafael Sebastián', 'Raimundo Marques do Nascimento Neto', 'Ray da Silva Basilio', 'Rayen Naji', 'Rayson Laroca', 'Raúl A. Feijóo', 'Regina C. Almeida', 'Regina Tortorella Reani', 'Reinaldo Antonio Gomes Marques', 'Reinaldo Clemente Fortes', 'Renan Costa', 'Renata E. Onety', 'Renata Gerhardt de Barcelos', 'Renato Assunção', 'Ricardo Fonseca Couto', 'Ricardo H. C. Takahashi', 'Ricardo J. G. B. Campello', 'Ricardo Mombelli Filho', 'Roberta Baldo Bacelar', 'Rodrigo César Pedrosa Silva', 'Rodrigo Minetto', 'Rodrigo Moreira Faleiro', 'Rodrigo Silva', 'Rodrigo Weber dos Santos', 'Rodrigo. W. Dos Santos', 'Roger C.N. Ngassi', 'Roger Corneille Ndjeumou Ngassi', 'Roseli Aparecida Francelin Romero', 'Rosielle da Costa Farias', 'Ruan Gustavo Rezende Silva', 'Ruy Freitas Reis', 'Ryosuke Kojima', 'S. L. J. L. Tinoco', 'S. McKee', 'S. McKee', 'Sammuel Ramos Silva', 'Saulo Neves Matos', 'Sergio Rafael Diaz-Miguel Coca', 'Serhiy Yanchuk', 'Sharmy Sarvanantham', 'Sheila Cruz Araújo', 'Shoichi Ishida', 'Silvana Morita Melo', 'Simone Queiroz Pantaleão', 'Solange Santana Guimarães Morais', 'Stefânia P. R. Ventura', 'Tanishq Garg', 'Tathiane Mayumi Anazawa', 'Tatiana Barreto dos Santos', 'Tatiana Barreto dos Santos', 'Tatiane Kelly Barbosa de Azevêdo', 'Thabata Roberto Alonso', 'Thais Cláudia Roma de Oliveira Konstantyner', 'Thales Kronenberger', 'Thales Wulfert Cabral', 'Thiago C. Cecote', 'Thiago Fontes Santos', 'Thiago Schons', 'Thomás V. B. Pinto', 'Tiago de Oliveira Furlam', 'Tulin D. Cil', 'Tábata S. Garcia', 'Túlio Safar Sarquis Soares', 'Ugo Corrà', 'V.G. Ferreira', 'Valdemir Garcia Ferreira', 'Valtair Severino dos Santos', 'Valter Estevam', 'Valéria Carvalho', 'Valéria Silva dos Santos', 'Valéria de Carvalho Santos', 'Vander L. de S. Freitas', 'Vander Luis de Souza Freitas', 'Victor Hugo C. de Albuquerque', 'Victoria Delgado', 'Villaneve de O. Soares', 'Villeneve de Oliveira Soares', 'Vimal H. Prajapati', 'Vincius B. M. Barros', 'Vinicius Silveira Bastos', 'Vinícius Andrade Queiroz', 'Vinícius Augusto Reis Almeida', 'Vinícius Gonçalves Maltarollo', 'Vinícius Sousa Pietra Pedroso', 'Vitor N. Coelho', 'Weiling Katherine Yih', 'Wellington Souza', 'Weslei Lima de Figueiredo', 'William Alexandre Manzan', 'Wilson M. Lopes', 'Yan Zhuang', 'Yan Zhuang', 'Yasushi Okuno', 'Zenóbio Santos', 'the Minas Gerais Traumatic Brain Injury Study Group', 'Álvaro Guarda', 'Ãngela Corbellini', 'Érica Leandro Marciano Vieira']
- **[3]** (273) ['A. L. L. Aquino', 'Adilson Marques da Cunha', 'Adriano Neves de Paula e Souza', 'Afrânio de Castro Souza', 'Ahmed Ali Abdalla Esmin', 'Alexandre Plastino', 'Aline Norberta de Brito', 'Allexandre Fortes da Silva Reis', 'Alysson A. Mendonca', 'Amintas Brandão', 'Ana Luiza de C. Paula', 'Ana Paula Aguiar', 'Anand Subramanian', 'Anderson Zudio', 'Andre Luiz Barroso Almeida', 'Andrew V. Bradley', 'André Fonseca Amâncio', 'André Hora', 'André L. L. Aquino', 'André L. S. Souza', 'André Luiz Lins de Aquino', 'André Luyde da Silva Souza', 'André Luís Barroso Almeida', 'Andréa Cynthia Santos', 'Angelo Sifaleras', 'Angélica Aparecida Moreira', 'Antonio Carlos Nazare', 'Antonio De Miguel', 'Antônio José C. Rodrigues', 'Antônio José da Cunha Rodrigues', 'Antônio Miguel Vieira Monteiro', 'Arthur Alexi', 'Bertha Koiffmann Becker', 'Breno Totti Maia', 'Brian Rust', 'Bruno Jhonatan Costa Lima', 'Bárbara Letícia Rodrigues Milagres', 'Camila Carriao Machado Garcia', 'Carlos Dobler-Morales', 'Carlos Eduardo da Gama Torres', 'Caroline Prodhon', 'Celso Massaki Hirata', 'Christian Prins', 'Ciro Vianelo', 'Cleiton Silva Tavares', 'Clodoveu Augusto Davis Jr.', 'Cláudia Torres Codeço', 'Cláudio Barbieri da Cunha', 'Cristiana Barbosa Bentes', 'Daniel Sadamo Hirayama', 'Danilo Boechat', 'Debra A. Hensgen', 'Dutra Aguiar', 'Edcarllos Santos', 'Edgar Toshiro Yano', 'Eduardo Fernandes', 'Eduardo Figueiredo', 'Eduardo Figueiredo', 'Eduardo Figueiredo', 'Eduardo Uchoa', 'Eduardo de Oliveira Ferreira', 'Elaine Keith', 'Euler Horta Marinho', 'Evaldinolia Gilbertoni Moreira', 'Everaldo Antônio Lopes', 'Felipe Lopes Vieira Vasconcelos', 'Felipe P. do Carmo', 'Fernanda Yuri Kimura', 'Fischer Ferreira', 'Flávia da Fonseca Feitosa', 'Flávio Codeço Coelho', 'Francesca Mirabile', 'Fred Fonseca', 'Frederico Augusto de Cezar Almeida Gonçalves', 'Gabriel Carvalho Domingos da Conceição', 'Gabriel Estevão', 'Gabriel Machado', 'Gabriel Natã de Souza Fernandes', 'Genaína Nunes Rodrigues', 'Gilberto Câmara', 'Gislaine Fongaro', 'Gleison Brito', 'Greet Vanden Berghe', 'Guilherme Aparecido Gregorio', 'Guilherme Souza Monteiro', 'Gustavo Peixoto Silva', 'Gustavo Silva Paiva', 'Haroldo Gambini Santos', 'Harrison de Lana Araújo e Silva', 'Hasan Murat Afsar', 'Hatice Çalık', 'Heder Dorneles Soares', 'Howard Jay Siegel', 'Hugues Dubedout', 'I. M. Coelho', 'Igor Machado Coelho', 'Igor Morais', 'Igor Muzetti Pereira', 'Ima Célia Guimarães Vieira', 'Isabel M.D. Rosa', 'Izabel Cristina dos Reis', 'Izaias Machado Pessoa Neto', 'J. Thompson', 'Janne Cavalcante Monteiro', 'Janniele A. Soares', 'Jefferson Pereira Caldas dos Santos', 'Jonatas B. C. Chagas', 'Jordi Alves Reinsma', 'Jorge Bernardino', 'Jorge von Atzingen dos Reis', 'José A. Ferreira', 'José Augusto Penteado Aranha', 'José Estevão Eugênio de Resende', 'José Estevão Eugênio de Resende', 'José Francisco V. Rezende', 'José Joaquín Carvajal Cortés', 'José Maria do Carmo Bento Alves', 'José Nagib Cotrim Árabe', 'Joubert Castro Lima', 'Joubert de Castro Lima', 'João Bosco Mangueira Sobral', 'João Carlos Setúbal', 'João Fernando Gonçalves Ferreira', 'João Paulo Diniz', 'João Pedro Oliveira Batisteli', 'João Tácio C. Silva', 'Julien Michallet', 'Junior Guilherme de Silva', 'Juvêncio Geraldo de Moura', 'Jéssica Natália Miranda Paiva', 'Júlia Cária de Freitas', 'Júlio César Ferreira', 'Júnior Rhis Lima', 'Jürgen Pannek', 'Kamila Takayama Lyra', 'Kemuel Marvila', 'Laerte Xavier', 'Larissa Ferreira Rodrigues Moreira', 'Leandro Márcio Moreira', 'Leandro Silva', 'Leandro de Araújo Lima', 'Leandro do C. Martins', 'Leonardo C.R. Soares', 'Leonardo Cabral da Rocha Soares', 'Leonardo S. Santos', 'Leonardo de Souza Cimino', 'Letícia Lott', 'Lincoln N. Santos', 'Luana Fleury', 'Lucas Henrique Moreira Silva', 'Lucas Martins Stolerman', 'Lucinéia Medeiros', 'Luidi Gelabert Simonetti', 'Luis H.L. Nascimento', 'Luiz Alexandre Hiane da Silva Maciel', 'Luiz Antônio Fernandez de Salles', 'Luiz Antônio Nogueira Lorena', 'Luiz Macêdo Farias', 'Luiz Satoru Ochi', 'Líliam César de Castro Medeiros', 'Lúbia Vinhas', 'Lúcia M. A. Drummond', 'M. Gherrity', 'M. Halderman', 'Maillene Rodrigues Lisboa', 'Manoel Stilpen', 'Marcella Bernardo', 'Marcelo Edivan', 'Marcelo Rodrigues de Holanda Maia', 'Marco Antonio Moreira de Carvalho', 'Marco Antônio Moreira Carvalho', 'Marco Túlio Valente', 'Marcone Jamilson Freitas Souza', 'Marcos A. Guerine', 'Marcos Vinícius Andrade de Campos', 'Maria Célia da Silva Lanna', 'Maria Isabel Sobral Escada', 'Mariza Salvador Souza Bicalho', 'Matheus Inácio Batista Santos', 'Matheus L. Silva', 'Matheus Leonidas Silva', 'Matheus Nohra Haddad', 'Matheus de Oliveira Correia', 'Matthew J. Smith', 'Matthew Kussow', 'Maurício Micoski', 'Maíra Moreira Morais', 'Mário Henrique de Paiva Perché', 'Nalvo F. Almeida', 'Nei Yoshihiro Soma', 'Nelson Maculan', 'Nildimar Alves Honório', 'Nouredine Melab', 'Otávio Augusto Souza Rosa', 'P.A.S. Gonçalves', 'Pablo Luiz Araújo Munhoz', 'Pablo Rodrigo De Oliveira Silva', 'Patrick Moreira Rosa', 'Paula Prazeres Magalhães', 'Paulo Henrique dos Santos', 'Pedro Henrique González', 'Pedro Henrique Silva-e-Souza', 'Pedro Lucas Damasceno', 'Pedro R. Andrade', 'Philippe Yves Paul Michelon', 'Puca Huachi Vaz Penna', 'Rachel Carlos Duque Reis', 'Rafael Coelho Monte Alto', 'Rafael de Magalhães Dias Frinhani', 'Raian Vargas Maretto', 'Raphael Felipe de Carvalho Prates', 'Raphael Kramer', 'Raquel Martins Lana', 'Renan da Silva Moreira', 'Renata Machado de Assis', 'Renato Adriane Alves Ruas', 'Renaud Masson', 'Ricardo Farias', 'Richard F. Freund', 'Robert M. Ewers', 'Rodolfo Ferreira Resende', 'Rodolfo Pereira Araújo', 'Rodrigo Bonifácio', 'Rodrigo Brito', 'Rodrigo Martins Pagliares', 'Rodrigo Moreira', 'Rodrigo Reis Pereira', 'Rodrigo Rocha Silva', 'Romulo Nascimento', 'Rubens Correia', 'S. Ribas', 'Sabir Ribas', 'Sadia E. Ahmed', 'Samuel Queiroz Souza Rocha', 'Saulo Cabral Silva', 'Seiji Isotani', 'Sergio Faria', 'Silvana Amaral', 'Simon Moulds', 'Simone De Assis Alves da Silva', 'Stefano C. Crema', 'Stephen L. Ambrosius', 'Sávio Ribas', 'Sélio Guilherme da Silva Filho', 'Sérgio de Souza', 'Sílvia Grasiella Moreira Almeida', 'T. Kidd', 'Tarick Melo', 'Tarik De Melo e Silva Rocha', 'Teobaldo Bulhões', 'Teobaldo L. Bulhões Júnior', 'Thayllon Ryan Bragança de Almeida', 'Thays A. Oliveira', 'Thiago Giachetto De Araujo', 'Thibaut Vidal', 'Tiago Alves Silva', 'Tiago França Melo de Lima', 'Tiago Garcia de Senna Carneiro', 'Tony Wauters', 'Túlio A. M. Toffolo', 'Uéverton S. Souza', 'Vander Alves', 'Victor Hugo Vidigal Corrêa', 'Victor Teixeira de Melo Mayrink', 'Vieira Monteiro', 'Vinícius Petrucci', 'Vínicius Gandra Martins Santos', 'Washington Sena de Franca Silva', 'Yan Nalon', 'Yghor Ribas', 'Álvaro Eduardo Eiras', 'Érica Barbosa Felestrino', 'Érika Fidêncio']
- **[4]** (203) ['A.O. Azevedo', 'Adriano C. M. Pereira', 'Adriano Veloso', 'Aidene Godinho', 'Alan Filipe Santana', 'Alberto H. F. Laender', 'Alex L. Sessions', 'Alexandre Magno Sousa', 'Aline Rafaela Nascimento', 'Alison M. Piasecki', 'Allan J.C. Silva', 'Altigran Soares da Silva', 'Amanda Sávio Nascimento e Silva', 'Ana Cláudia Machado', 'Ana Paula Couto da Silva', 'Ana Paula de Carvalho', 'Anderson Almeida Ferreira', 'Andressa Aparecida Santana Furtini', 'Andréa Iabrudi Tavares', 'Anna M. Martini', 'Antônio Augusto Braighi', 'Antônio Pereira de Souza Júnior', 'Ariadne Maria Brito Rizzoni Carvalho', 'Arndt Schimmelmann', 'Arthur Miranda Gomes', 'Athila Leandro de Oliveira', 'Berthier A. Ribeiro-Neto', 'Brayan Neves', 'Breno de Sousa Matos', 'Bruno Guazzelli Batista', 'Bruno Tardiole Kuehne', 'Bráulio M. Veloso', 'Caio Viana', 'Cara L. Davis', 'Carlos Henrique Gomes Ferreira', 'Carlos Henrique do Vale e Silva', 'Carlos da Silva Junior', 'Caroline Mendonça Nogueira Paiva', 'Celeste Magela Campos da Silva', 'Charith Perera', 'Cibele Oliveira Ferreira', 'Cristiano Nascimento', 'D. S. Raslan', 'Daiane Leandro De Oliveira', 'Daniel A. Stolper', 'Daniel José Chaves Ferreira', 'Daniel M. Prates', 'Daniel N. Junqueira', 'Daniela Meirelles Andrade', 'Danilo Costa Marim Segura', 'Davi de Castro Reis', 'David L. Valentine', 'Denilson Alves Pereira', 'Dionisio Leite', 'Dionisio Machado Leite Filho', 'Dâmaris Silveira', 'Edré Moreira', 'Edvard Martins de Oliveira', 'Edward A. Fox', 'Elisa Guimarães Cozadi', 'Elisa Tuler', 'Elton Jose Da Silva', 'Emília Alves de Souza', 'Eugênio V. Santos Neto', 'F. J. A. Matos', 'Fabricio Murai Ferreira', 'Fabrício Murai', 'Felipe Guerra Carneiro', 'Felipe Leandro Andrade da Conceição', 'Fernanda Luíza de Sousa', 'Fernanda Nunes Maciel', 'Filipe Moura', 'Flávio A. Amaral', 'Flávio Luis Cardeal Pádua', 'Francisco Castilho Alcaraz', 'Francisco Figueiredo Vasconcelos', 'Frank Castilio Alencar', 'G.S.B. Viana', 'Gabriel Franco Jallais', 'Gabriel Peres Nobre', 'Gabriel Resende Gonçalves', 'Gabriela Miranda Teixeira', 'Geoffrey S. Ellis', 'Geovana S. Oliveira', 'Geovana S. de Oliveira', 'Giani D. Silva', 'Giani David Silva', 'Gilson Faria Costa', 'Giordano Paoletti', 'Giovana Piorino', 'Giulio Rossetti', 'Glauber Dias Gonçalves', 'Guilherme Dal Bianco', 'Guilherme Fonseca', 'Guilherme O. Santos', 'Guilherme S. Patrício', 'Guilherme T. de Assis', 'Guilherme Tavares de Assis', 'Guilherme Tavares de Assis', 'Gustavo Oliveira de Siqueira', 'Helen C. S. C. Lima', 'Iago Breno Araujo', 'Idílio Drago', 'Igor Dimitri Gama Duarte', 'Jessica Costa', 'John M. Eiler', 'Joice Marques Pallone', 'Jose Martins da Rosa', 'Jose R. Torres Neto', 'José Roberto Soares Scolforo', 'João Paulo Prata Costa', 'João Pedro Lobo', 'Julio Cesar Soares Dos Reis', 'Jussara M. Almeida', 'Jussara Marques Almeida', 'Jéssica Rafaela Da Costa', 'Júlia Stancioli', 'Júlio C. S. Reis', 'Júlio Cézar Estrella', 'Larissa Malagoli', 'Laura Lima Dias', 'Laís Soares Caldeira', 'Leandro Neiva Lopes Figueiredo', 'Leonardo Chaves Dutra da Rocha', 'Liuri Jorge', 'Lourenço Alves Pereira', 'Luan Soares de Souza', 'Luca Vassio', 'Lucas A. Camelo', 'Lucas Junqueira Adami', 'Luciano V. B. Espiridião', 'Luis Fonseca', 'Luis Guilherme G. Da Fonseca', 'Luis Hideo Vasconcelos Nakamura', 'Luisa Laura Linhares', 'Luiz H. Nunes', 'Luiz Henrique Nunes', 'Luzia Kalyne Almeida Moreira Leal', 'Marcelo M. R. Araújo', 'Marco Mellia', 'Marco Túlio M. Madeira', 'Marcos André Gonçalves', 'Marcos José Santana', 'Marcos Paulo Fontes Feitosa', 'Marcos Paulo de Oliveira Pereira', 'Marcos Vinicius Oliveira Souza', 'Maria Eloysa Santos de Castro', 'Marisa Vasconcelos', 'Martin Schoell', 'Martino Trevisan', 'Mateus José da Silva', 'Mateus da Mata Melo', 'Mateus do Carmo Eleto Hamade', 'Matheus F. C. Barros', 'Matheus S. Azevedo', 'Maycon Leone Maciel Peixoto', 'Michael D. Lewan', 'Michael J. Lawson', 'Moisés Henrique Ramos Pereira', 'Monique Scalco Soares Siqueira', 'Márcio Silva', 'Mário H. G. Freitas', 'Nara Raquel D. Andrade', 'Nívio Ziviani', 'Oscar William N. de Carvalho', 'Otávio R. Venâncio', 'P. M. Oliveira', 'Paulo Henrique Montagnana Vicente Leme', 'Paulo Sérgio Lopes de Souza', 'Priscila Sad de Sousa', 'Rafael M. de O. Libardi', 'Regina Helena Carlucci Santana', 'Renan Saldanha Linhares', 'Ricardo G. Cota', 'Ricardo da Silva Torres', 'Richardy R. Tanure', 'Rodrigo Silva', 'Rodrigo Silva ALVES', 'Rodrygo L. T. Santos', 'Ronan  Silva Ferreira', 'Rosemeire B. Alves', 'S.S. Shusta', 'Samuel S. Gomes', 'Saul Sousa da Rocha', 'Silmar Antonio Travain', 'Stephan Araújo Costa', 'Stephan Reiff‐Marganiec', 'Taiana M. Zenha', 'Tales Mota Machado', 'Tarsys Fonseca Franca', 'Thiago A. Godoi', 'Victor Gonçalves Lima', 'Victor Martins', 'Vinicius Carneiro Ferraz', 'Vinícius da Fonseca Vieira', 'Vinícius da Fonseca Vieira Vieira', 'Víctor Cussiol Macul', 'Vítor Mangaravite', 'Wagner Meira', 'Washington Luiz Miranda da Cunha', 'Weiguo Fan', 'Yulin Tang', 'Ítalo M. Pereira']
- **[2]** (191) ['Ademar Takeo Akabane', 'Aguimar Ribeiro', 'Aissa Hadj Mohamed', 'Alan Valejo', 'Aldri Luiz dos Santos', 'Alejandro Martins de Freitas', 'Alex Vitorino', 'Alexandre Salles da Cunha', 'Aline Carneiro Viana', 'Aline Carneiro Viana', 'Aline Souza', 'Allan Mariano De Souza', 'Andreas Pitsillides', 'André B. Campolina', 'André F. V. Fonseca', 'André Luiz Marques Serrano', 'Antonio Coutinho', 'Antonio G. P. Lobato', 'Antonio Loureiro', 'Antônio A. F. Loureiro', 'Artur Ziviani', 'Azzedine Boukerche', 'Ben Dêivide de Oliveira Batista', 'Benjamin K. Ng', 'Bernardo Roberto Andrade Silva', 'Braulio A. M. Souza', 'Bruno S. Faiçal', 'Bruno Yuji Lino Kimura', 'Bárbara R. Mateus', 'Carlos A. F. Teodoro', 'Carlos Danilo Miranda Regis', 'Carlos Marcelo Pedroso', 'Carnot Braun', 'Celso A. R. L. Brennand', 'Cesar Marcondes', 'Chan–Tong Lam', 'Cintia Ellen Giarola', 'Claudio M. de Farias', 'Clayson S. F. de S. Celes', 'Cristiano Borges Cardoso', 'Cristiano Grijó Pitangui', 'Cristiano M. Da Silva', 'Cristiano M. Silva', 'Cristiano Maciel Silva', 'Daniel Bortot de Salles', 'Daniel Ludovico Guidoni', 'Daniela Carine Ramires de Oliveira', 'Daniella Castanheira Bartholomeu', 'Dhélio B. Pereira', 'Diego Oliveira Rodrigues', 'Diogo M. F. Mattos', 'Douglas D. Lieira', 'Dênis Rosário', 'Edimilson Batista dos Santos', 'Edivaldo Pastori Valentini', 'Eduardo Cardoso Melo', 'Eduardo Cerqueira', 'Eduardo Freire Nakamura', 'Erick Guilherme Peixoto de Lucena', 'Euclydes N. Gottsfritz', 'Fabíola Greve', 'Felipe D. Cunha', 'Fernanda Sumika Hojo de Souza', 'Fernando G. D. C. Ferreira', 'Filza Javed', 'Frances Albert Santos', 'Francisco Airton Silva', 'Fábio Luciano Verdi', 'Fábio Lúcio Lópes de Mendonça', 'Gabriel Tomiatti Andreazi', 'Gabriel Ukstin Talasso', 'Geraldo P. Rocha Filho', 'Geraldo P. Rocha Filho', 'Geraldo Robson Mateus', 'Graziela Maria Zaniní', 'Guilherme G. Costa', 'Guilherme Maia', 'H. S. Ramos', 'Heitor Freitas', 'Heitor S. Ramos', 'Hericson Dos Santos', 'Horácio A.B.F. Oliveira', 'Igor Jochem Sanz', 'Jauberth Abijaude', 'Jhon Jorge', 'Joahannes B. D. da Costa', 'Jonathas A. de Oliveira', 'Jonathas Alves de Oliveira', 'Jorge A. D. Barreto', 'Jose Alberto Coretti', 'Jose Torres Neto', 'José C. M. Oliveira', 'José Carlos Martins Oliveira', 'José Marcos S. Nogueira', 'José Rodrigues Torres Neto', 'João Fernando Machry Sarubbi', 'João Paulo Silva de Freitas', 'João Pedro Silva Bicalho', 'Judy C. Guevara', 'Jó Ueyama', 'L. Wellington', 'Leandro  Aparecido Villas', 'Leobino N. Sampaio', 'Leobino Sampaio', 'Leonardo Alvarenga Lopes Santos', 'Leonardo Alvarenga Lopes Santos', 'Lilian Lacerda Bueno', 'Lourenço A. Pereira Júnior', 'Lucas Bastos', 'Lucas Diniz Silva', 'Lucas F. M. da Silva', 'Lucas Machado de Souza', 'Lucas Marchisotti De Souza', 'Lucas Vidigal', 'Luis F. G. Gonzalez', 'Luis Fernando Uria Garcia', 'Luiz Felipe Ramos Turci', 'Lígia F. Borges', 'Marco Antônio Schiavon', 'Marco Carlos Uchida', 'Mariana Santos Cardoso', 'Martin Andreoni Lopez', 'Marília Curado', 'Massilon L. Fernandes', 'Massilon Lourenço', 'Matheus A. S. de Jesus', 'Matheus F. Rodrigues Santos', 'Matheus Leal', 'Matheus Pereira Leal', 'Matheus Sanches Quessada', 'Mauro Shugiro Tada', 'Max do Val Machado', 'Maycon Silva', 'Michael Taynnan Barros', 'Michel Gendreau', 'Michele Nogueira', 'Michele Nogueira', 'Moisés R. N. Ribeiro', 'Moysés M. Lima', 'Nascimento Pedro Paulo Liborio Lima', 'Natália Satchiko Hojo de Souza', 'Natália Satchiko Hojo-Souza', 'Neivaldo I. Matos Filho', 'Nelson L. S. da Fonseca', 'Otto Carlos M. B. Duarte', 'Paola Brustolini', 'Paulo H. L. Rettore', 'Pedro Dutra Drummond', 'Pedro H. Barros', 'Pedro Henrique Corrêa de Araújo Barros', 'Pedro O. S. Vaz de Melo', 'Pedro Paulo Libório Lima do Nascimento', 'Rafael Lima Costa', 'Rafael T. de Sousa', 'Rafael Veiga', 'Raquel A. F. Mini', 'Raquel S. Cabral', 'Regina Borges De Araujo', 'Regis Francisco Teles Martins', 'Renan Morais', 'Renan Pereira Araujo', 'Ricardo Takume Yokoyama', 'Ricardo Toshio Fujiwara', 'Richard W. Pazzi', 'Rickson Pereira', 'Roberto Sadao Yokoyama', 'Robson E. De Grande', 'Rodolfo I. Meneguette', 'Rodolfo da Silva Villaça', 'Roger Immich', 'Rui Augusto Drumond Mendonça', 'Samuel Moreira Abreu Araújo', 'Sandra Sampaio', 'Sarita Mazzini Bruschi', 'Somayeh Mokhtari', 'Sílvio Queiroz', 'Thaís Adriany de Souza Carvalho', 'Thiago H. Silva', 'Thiago R. de Moraes', 'Thiago S. Gomides', 'Tiago Antônio de Oliveira Mendes', 'Túlio Polido', 'Ulfat Tahireen', 'Villas Leandro Aparecido', 'Vinicius W.C. Morais', 'Vinícius P. Gonçalves', 'Viviane de Souza Coelho', 'Waasila Jassat', 'Weld Lucas Cunha', 'Yan V. Brandao', 'Ítalo Valcy']
- **[5]** (142) ['Agatha Caveda Matheus', 'Agnaldo J. Rocha Reis', 'Alan Robert Resende de Freitas', 'Alejandro Bernal‐Ibáñez', 'Amilton Vieira', 'Ana Gabriela Melo', 'Ana Silva', 'Andrew Fonsêca', 'André Martorelli', 'António José Figueiredo', 'Antônio Ricardo de Toledo Gagliardi', 'Armin Salimi', 'Baoli Wang', 'Bernardo R. Quintella', 'Bruno Alberto Soares Oliveira', 'Caio Parente Barbosa', 'Carlos Alberto Severiano', 'Carlos Ernesto', 'Catarina Pinho', 'Chetan Midha', 'Clara Menegale', 'Claudionor N. Coelho', 'Danilo Sipoli Sanches', 'David Alister Lowther', 'Dilson Borges Ribeiro', 'Diogo Rodrigo Ferreira Ribeiro', 'Donald David Davendra', 'Edgar Soares', 'Emerson Cruz de Oliveira', 'Emerson Filipino Coelho', 'Erika Lamkowski Naka', 'Eva Cacabelos', 'Evandro Fornias Sperandio', 'Felipe Campelo', 'Fernando Cortez Sica', 'Fernando de Paiva Conte', 'Francisco Zacaron Werneck', 'Frederico Gadelha Guimarães', 'Gabriel Bicalho Ferreira', 'Giulia Zanon de Castro', 'Gonçalo Silva', 'Greice Maria Silva da Conceição', 'Harry D. Foster', 'Hugo Vinicius Bitencourt', 'Hélder Seixas Lima', 'Hélder Zimmermann Oliveira', 'Hélia Marisa Vale-Gonçalves', 'Ignácio Gestoso', 'Issah Ibrahim', 'Ivan Henrique Yoshida', 'Jaime Arturo Ramírez', 'Joana Paupério', 'Joanna Helena Correia', 'Joaquim Lorenzetti', 'Jodanne Pereira', 'Jordi Boada', 'Josemar Coelho Felix', 'João B. A. London Jr', 'João Canning‐Clode', 'João Gama Monteiro', 'João Pedro Meneses', 'João Queirós', 'Jéferson Macedo Vianna', 'Kang Chang', 'Kieran Humphries', 'L. Vollmer', 'Larri Junior', 'Leandro Lomar', 'Leonardo Augusto Ferreira', 'Leonardo Seligra Lopes', 'Lucas Vieira Vilas Boas de Almeida', 'Luciano Perdig�ão Cota', 'Luiz Augusto Facury de Souza', 'M. Li', 'Manuel Vieira', 'Marc Fernández', 'Marcel Chacon Gonçalves', 'Marcello Romiti', 'Marcelo Eustáquio Silva', 'Marcelo de Oliveira Matta', 'Marco Santos', 'Marcos Antônio Alves', 'Maria Clara P. Amorim', 'Maria Lúcia Pedrosa', 'Mariana Regina Pinto Pereira', 'Marielle Cristine de Carvalho Dantas', 'Marta Florido', 'Martim Bottaro', 'Matheus Cascalho dos Santos', 'Miguel Pessanha Pais', 'Miguel Porto', 'Min Li', 'Min Li', 'Min Li', 'Min Li', 'Min Li', 'Miri Weiss Cohen', 'Mohammad Hossain Mohammadi', 'Nathalia F. Dias', 'Nenad Mladenović', 'Nina Barreira', 'Noelia Ríos', 'Omid Orang', 'Oriane Magela Neto', 'Patrícia Neves', 'Patrício Ramalhosa', 'Paulo C. Alves', 'Paulo J. Fonseca', 'Paulo Miranda', 'Pedro Rui Beja', 'Petrônio Cândido de Lima e Silva', 'Rafaella Medugno', 'Raül Triay‐Portella', 'Ricardo O. Duarte', 'Ricardo Pita', 'Ricardo S. Prado', 'Rinaldo Cardoso dos Santos', 'Rita Carriço', 'Roberto Vaz Juliano', 'Rodolfo Ayala Lopes', 'Rodolfo Leite Arantes', 'Rodrigo César Pedrosa Silva', 'Sajid Hussain', 'Sammuel Ramos da Silva', 'Sebastián Muñoz-Duque', 'Severino Brito', 'Sidney Glina', 'Silvio Okubo', 'Stefan Walzer', 'Sávio da Silva', 'Tamires Martins Rezende', 'Tatiana Martins Tilli', 'Thais Eduarda Caetano Feitosa', 'Thiago Azevedo de Oliveira', 'Thiago Chaves', 'Thomás Gouvêa', 'Vahid Ghorbanian', 'Vanessa Miranda Oliveira', 'Victor Zuniga Dourado', 'Vinícius Tonon Lauria', 'Vitor Alonso Cleto', 'Winter Figueiredo']
- **[7]** (88) ['A. M. Silva', 'Adriano Lages dos Santos', 'Alan Cândido de Souza', 'Alex Damiany Assis', 'Alexandre Wagner Chagas Faria', 'Alexsander C.A.A. Costa', 'Alexssander F. Cândido', 'Aline Martins Dias', 'Alvaro B. Cunha', 'André Lemos', 'Antônio P. Braga', 'Arthur Bernardo Assumpção Pinto', 'Augusto Júnio Guimarães', 'Augusto Mafra', 'Brayan James', 'Brayan René Acevedo Jaimes', 'Bruno P. Santos', 'Carla Caldeira Takahashi', 'Carlos H. G. Ferreira', 'Carlos Júlio Tierra-Criollo', 'Cayley Guimarães', 'Celso Luiz de Souza', 'Cristiano Leite de Castro', 'D.A.C. Silva', 'Diana Maria Gallicchio Domingues', 'Diego S. N. dos Santos', 'Diego Sanches Nere dos Santos', 'Diego Sanches Nere dos Santos', 'Eduardo S. Ribeiro', 'Edwin David Lughofer', 'Elcio Hideiti Shiguemori', 'Elias J. R. Freitas', 'Elias José de Rezende Freitas', 'Felipe Castanheira Morais', 'Felipe V. Campos', 'Felipe dos Anjos Rodrigues Campos', 'Frank Sill Torres', 'Frederico Gualberto Ferreira Coelho', 'Gabriel Lara', 'Gilda Aparecida de Assis', 'Gustavo Augusto Pires', 'Gustavo L. Silva', 'Gustavo Matheus de Almeida', 'Gustavo Penna', 'Gustavo Rodrigues Lacerda Silva', 'Haroldo Fraga de Campos Velho', 'Hilton de Oliveira Mota', 'Honovan Paz Rocha', 'Igor Pereira Gomes', 'Jamisson J. Júnior', 'Janier Arias-García', 'Jones Yudi', 'João Victor Evaristo Mendanha', 'Juan Camilo Fonseca Galindo', 'Leidy Julieth Acevedo Jaimes', 'Leonardo J. Silvestre', 'Liliane Gade', 'Lourenço R. G. Araújo', 'Luiz Carlos Bambirra Torres', 'Marcus Vinícius Freitas Diadelmo', 'Maria Fernanda Barbosa Wanderley', 'Mateus T. Braga', 'Mateus Vilela Oliveira', 'Matheus Nogueira Salgado', 'Murilo Menezes', 'Murilo Menezes', 'Murilo Vale Ferreira Menezes', 'Paulo C. Neto', 'Paulo Cirino Ribeiro Neto', 'Paulo Vitor de Campos Souza', 'Paulo Vitor do Carmo Batista', 'Ramon Lopes', 'René Natowicz', 'Rodrigo A. Coelho', 'Sady Antônio Santos Filho', 'Thiago Coutinho', 'Thiago Silva Rezende', 'Thiago de Almeida Ushikoshi', 'Thomas Beltrame', 'Turíbio Tanus Salis', 'V.T. Lino', 'Vanessa Souza Araújo', 'Vincius Jonathan Silva Araujo', 'Vitor Ferreira Torres', 'Vítor Mourão Hanriot', 'Wagner José de Alvarenga Júnior', 'Wagner Narde', 'Yan V. G. Ferreira']
- **[6]** (75) ['Ademir Rafael Marques Guedes', 'Aditya Nigam', 'Alex J. Cuadros-Vargas', 'Alexei Manso Corrêa Machado', 'Amrit K. Kamboj', 'Anderson Luis Cavalcanti Sales', 'Anjith George', 'Antoni Mauricio', 'Arnaldo de Albuquerque Araújo', 'Benjamin Perret', 'Carlos Caetano', 'Daniel A. Gutierrez-Pachas', 'David Gabriel Choqueluque Roman', 'Dayse Garcia Miranda', 'Deepak Kumar Jain', 'Eduardo Alves do Valle Junior', 'Edward Cayllahua-Cahuina', 'Edwin Jonathan Escobedo Cárdenas', 'Erick Gomez-Nieto', 'Ernesto Cuadros-Vargas', 'Fadi Boutros', 'Fillipe D. M. de Souza', 'Fábio A. M. Cappabianco', 'Fŕed́eric Precioso', 'George Luiz Lins Machado-Coelho', 'Geraldine Hinojosa Torres', 'Germain Garcia-Zanabria', 'Graziela S. Araújo', 'Guillermo Cámara Chávez', 'Hazım Kemal Ekenel', 'Hugo Eduardo Ziviani', 'Iyyakutti Iyappan Ganapathi', 'Jan Niklas Kolf', 'Jean Cousty', 'Jonathan Durand Espinoza', 'Jorge López', 'Jorge Poco', 'Jose Castro-Ochante', 'José Díaz', 'José Rodríguez-Melquiades', 'Júlia Epischina Engrácia de Oliveira', 'Karla Otiniano-Rodríguez', 'Leonardo Bombonato', 'Lourdes Ramírez Cerna', 'Luana Isabel Gonçalvez de Lima', 'Marco A. A. Silva', 'Matthieu Cord', 'Mauro Diaz', 'Muku Akasaka', 'Naoufel Werghi', 'Naser Damer', 'Neptalí Menejes Palomino', 'Pedro Saint Clair Garcia', 'Peter Peer', 'Rafael Henrique Vareto', 'Rensso Mora-Colque', 'Roberta B. Oliveira', 'Sajid Javed', 'Samira Santos da Silva', 'Selin GÖK IŞIK', 'Silvio Jamil F. Guimarães', 'Solange Ramos-Cooper', 'Sudeep Sarkar', 'Suellen Silva de Almeida', 'Sylvie Philipp‐Foliguet', 'Sébastien Marcel', 'Tetsushi Ohki', 'Thomas Martin Deserno', 'Valter Hudovernik', 'Victor Hugo Cunha de Melo', 'Vitomir Štruc', 'William Robson Schwartz', 'Yasuhiro Sato', 'Yukiko Kenmochi⋆', 'Žiga Emeršič']
- **[8]** (53) ['A M Vieira Marcos', 'Alessandra Martins Coelho', 'Alex Borges Vieira', 'Alice Faria', 'Ana Hamasuna', 'B Vieira Alex', 'Barath Raghavan', 'Cristiane Aparecida Lana', 'Deborah Caroline Rodrigues Oliveira', 'Eduardo P. M. Câmara Júnior', 'Ferreira Ricardo', 'Gabriel Pinto Toledo', 'Gerferson R. Coelho', 'Gustavo Pantuza', 'Icaro G. S. Moreira', 'Isabela de Castro Freitas', 'Isabela de Souza', 'Jean Freire', 'Jorge Lucas S. Luz', 'José Augusto M. Nacif', 'João Silva', 'Kauã Silva', 'Lucas B. Silva', 'Lucas Bragança', 'Lucas Caixeta', 'Lucas Duarte', 'Lucas Eduardo Ferreira', 'Lucas F. S. Duarte', 'Luiz Aguiar', 'Luiz F. M. Vieira', 'Luiz Felipe Aguiar', 'M Nacif Jose Augusto', 'Marcos A. M. Vieira', 'Maria Lúcia B. Villela', 'Matheus Salgueiro Castanho', 'Olavo A. B. Silva', 'Olavo Silva', 'Pablo Gabriel Silva Barroso', 'Pablo Goulart', 'Pedro Coura', 'Racyus Delano Garcia Pacífico', 'Rafael Bento', 'Ricardo Ferreira', 'Ricardo Ferreira', 'Salles V. G. Magalhães', 'Samira Silva', 'Sandra Souza Rodrigues', 'Simone D.J. Barbosa', 'Sofi a C. G. Guimaraes', 'Talles de Sousa Costa', 'Thales de Almeida', 'Élerson R. S. Santos', 'Ítalo F. S. Cunha']
- **[9]** (2) ['Carlos R. Lopes', 'José Romildo Malaquias']

## (c) CONTATOS RELEVANTES ENTRE LABORATÓRIOS

| professor_1 | lab_1 | professor_2 | lab_2 | peso |
| --- | --- | --- | --- | --- |
| Ricardo Augusto Rabelo Oliveira | iMobilis | Saul Emanuel Delabrida Silva | XR4GOOD | 30 |
| Andrea Gomes Campos | XR4GOOD | Ricardo Augusto Rabelo Oliveira | iMobilis | 19 |
| Carlos Frederico M. C. Cavalcanti | KyptoLab | Ricardo Augusto Rabelo Oliveira | iMobilis | 18 |
| Andrea Gomes Campos | XR4GOOD | Eduardo José da Silva Luz | CSI Lab | 5 |
| Andrea Gomes Campos | XR4GOOD | Jadson Castro Gertrudes | CSI Lab | 3 |
| Andrea Gomes Campos | XR4GOOD | Gladston Juliano Prates Moreira | CSI Lab | 3 |
| Eduardo José da Silva Luz | CSI Lab | Ricardo Augusto Rabelo Oliveira | iMobilis | 3 |
| Jadson Castro Gertrudes | CSI Lab | Reinaldo Silva Fortes | XR4GOOD | 3 |
| Jadson Castro Gertrudes | CSI Lab | Saul Emanuel Delabrida Silva | XR4GOOD | 3 |
| Anderson Almeida Ferreira | GAID | Reinaldo Silva Fortes | XR4GOOD | 2 |
| Eduardo José da Silva Luz | CSI Lab | Saul Emanuel Delabrida Silva | XR4GOOD | 2 |
| Pedro Henrique Lopes Silva | CSI Lab | Reinaldo Silva Fortes | XR4GOOD | 2 |
| Daniel Ludovico Guidoni | LCAD | Saul Emanuel Delabrida Silva | XR4GOOD | 2 |
| Andrea Gomes Campos | XR4GOOD | Rodrigo César Pedrosa Silva | CSI Lab | 1 |
| Anderson Almeida Ferreira | GAID | Eduardo José da Silva Luz | CSI Lab | 1 |
| Andrea Gomes Campos | XR4GOOD | Rafael Alves Bonfim de Queiroz | LCAD | 1 |
| Andrea Gomes Campos | XR4GOOD | Pedro Henrique Lopes Silva | CSI Lab | 1 |
| Anderson Almeida Ferreira | GAID | Gladston Juliano Prates Moreira | CSI Lab | 1 |
| Fernanda Sumika Hojo de Souza | LCAD | Vander Luis de Souza Freitas | CSI Lab | 1 |
| Eduardo José da Silva Luz | CSI Lab | Rafael Alves Bonfim de Queiroz | LCAD | 1 |
| Carlos Frederico M. C. Cavalcanti | KyptoLab | Fernanda Sumika Hojo de Souza | LCAD | 1 |
| Daniel Ludovico Guidoni | LCAD | Vander Luis de Souza Freitas | CSI Lab | 1 |
| Marco Antonio Moreira de Carvalho | GOAL | Saul Emanuel Delabrida Silva | XR4GOOD | 1 |
| Gladston Juliano Prates Moreira | CSI Lab | Rafael Alves Bonfim de Queiroz | LCAD | 1 |
| Reinaldo Silva Fortes | XR4GOOD | Valéria de Carvalho Santos | CSI Lab | 1 |
| Rodrigo Geraldo Ribeiro | XR4GOOD | Valéria de Carvalho Santos | CSI Lab | 1 |


## (d) CONTATOS FORA DA UFOP

| professor | colaboradores_externos | peso_externo | colaboradores_sem_afiliacao | peso_sem_afiliacao |
| --- | --- | --- | --- | --- |
| Daniel Ludovico Guidoni | 129 | 394 | 29 | 30 |
| Ricardo Augusto Rabelo Oliveira | 101 | 203 | 29 | 29 |
| Luiz Carlos Bambirra Torres | 57 | 181 | 18 | 20 |
| Fernanda Sumika Hojo de Souza | 64 | 174 | 4 | 4 |
| Carlos Henrique Gomes Ferreira | 66 | 170 | 16 | 16 |
| Rafael Alves Bonfim de Queiroz | 85 | 170 | 35 | 37 |
| Rodrigo César Pedrosa Silva | 104 | 158 | 25 | 25 |
| Guillermo Cámara Chávez | 62 | 141 | 2 | 2 |
| Andrea Gomes Campos | 63 | 132 | 12 | 12 |
| Racyus Delano Garcia Pacífico | 46 | 110 | 3 | 3 |
| Rodrigo Geraldo Ribeiro | 30 | 86 | 2 | 2 |
| Saul Emanuel Delabrida Silva | 44 | 85 | 9 | 10 |
| Anderson Almeida Ferreira | 55 | 83 | 8 | 9 |
| Tiago Garcia de Senna Carneiro | 44 | 79 | 9 | 9 |
| Jadson Castro Gertrudes | 32 | 67 | 8 | 9 |
| Gladston Juliano Prates Moreira | 28 | 63 | 6 | 9 |
| Ivair Ramos Silva | 35 | 62 | 2 | 2 |
| Eduardo José da Silva Luz | 37 | 60 | 13 | 16 |
| Vander Luis de Souza Freitas | 26 | 55 | 9 | 9 |
| Puca Huachi Vaz Penna | 32 | 53 | 0 | 0 |
| Pablo Luiz Araújo Munhoz | 22 | 44 | 6 | 11 |
| Joubert de Castro Lima | 27 | 44 | 9 | 9 |
| Reinaldo Silva Fortes | 20 | 37 | 8 | 9 |
| Aline Norberta de Brito | 17 | 35 | 0 | 0 |
| Carlos Frederico M. C. Cavalcanti | 17 | 33 | 21 | 22 |
| Pedro Henrique Lopes Silva | 29 | 31 | 24 | 41 |
| Euler Horta Marinho | 12 | 30 | 0 | 0 |
| Valéria de Carvalho Santos | 13 | 28 | 2 | 2 |
| Marco Antonio Moreira de Carvalho | 6 | 14 | 1 | 1 |
| Guilherme Tavares de Assis | 9 | 13 | 5 | 5 |
| Fernando Cortez Sica | 4 | 4 | 1 | 1 |
| Gustavo Peixoto Silva | 2 | 3 | 4 | 6 |
| José Romildo Malaquias | 1 | 1 | 0 | 0 |


## (e) CONTATOS INTERNACIONAIS

| professor | colaboradores_intl | peso_intl | paises |
| --- | --- | --- | --- |
| Ricardo Augusto Rabelo Oliveira | 71 | 218 | AR, AU, CA, CL, CN, ES, FI, FR, GB, IT, NL, NO, PT, US |
| Daniel Ludovico Guidoni | 22 | 197 | AU, AZ, CA, CY, FR, GB, IR, MO, PK, PT, US, ZA |
| Guillermo Cámara Chávez | 52 | 125 | AE, CH, CN, DE, FR, IN, IT, JP, PE, PT, SI, TR, US |
| Fernanda Sumika Hojo de Souza | 15 | 104 | CA, CY, GB, IR, PT, US, ZA |
| Andrea Gomes Campos | 24 | 100 | AU, CA, ES, GB, IT, NO, PT, US |
| Saul Emanuel Delabrida Silva | 20 | 91 | AU, AZ, CA, DE, FI, GB, KZ, NO, PK, PT, US |
| Rodrigo César Pedrosa Silva | 51 | 88 | BE, CA, CZ, ES, FR, GB, IL, IT, PT, RS, US |
| Eduardo José da Silva Luz | 18 | 60 | AU, CA, DE, ES, FR, GB, IT, NO, PE, PT, US |
| Gladston Juliano Prates Moreira | 13 | 57 | CA, DE, GB, IT, PT, US |
| Carlos Frederico M. C. Cavalcanti | 12 | 43 | FR, GB, GR, NO, PT, US |
| Racyus Delano Garcia Pacífico | 15 | 40 | ES, US |
| Ivair Ramos Silva | 17 | 35 | CA, NL, NO, US |
| Carlos Henrique Gomes Ferreira | 12 | 34 | DE, ES, GB, IT, US |
| Vander Luis de Souza Freitas | 12 | 31 | CA, DE, GB, IN, IT, PT, US |
| Anderson Almeida Ferreira | 15 | 27 | US |
| Joubert de Castro Lima | 16 | 26 | AU, GB, LU, PT, US |
| Marco Antonio Moreira de Carvalho | 7 | 23 | AU, BE, US |
| Luiz Carlos Bambirra Torres | 9 | 22 | AT, CA, CO, DE, FI, FR |
| Pedro Henrique Lopes Silva | 15 | 21 | CA, FI, FR, GB, IT, PE, PT, US |
| Reinaldo Silva Fortes | 7 | 21 | AR, AU, DE, FR, IT, PT, US |
| Puca Huachi Vaz Penna | 13 | 21 | AU, BE, CA, DE, ES, FR, GR, US |
| Rafael Alves Bonfim de Queiroz | 13 | 20 | CA, CO, DE, ES, GB, US |
| Jadson Castro Gertrudes | 7 | 19 | AU, CA, DE, DK, IT, PT, US |
| Tiago Garcia de Senna Carneiro | 13 | 18 | DE, FR, GB, PT, US |
| Valéria de Carvalho Santos | 6 | 8 | AR, DE, ES, GB, IT, PT, US |
| Guilherme Tavares de Assis | 1 | 6 | DE |
| Rodrigo Geraldo Ribeiro | 3 | 4 | AR, GB, NL, US |
| Pablo Luiz Araújo Munhoz | 1 | 3 | FR |
| Gustavo Peixoto Silva | 2 | 3 | BE, ES, US |
| Fernando Cortez Sica | 1 | 1 | ES, US |
| Euler Horta Marinho | 1 | 1 | DK |
| Aline Norberta de Brito | 0 | 0 |  |
| José Romildo Malaquias | 0 | 0 |  |


## (f) CONTATO MAIS IMPORTANTE DE CADA PROFESSOR

| professor | contato_principal | instituicoes | paises | peso | situacao |
| --- | --- | --- | --- | --- | --- |
| Aline Norberta de Brito | Marco Túlio Valente | Universidade Federal de Minas Gerais | BR | 7 | Fora da UFOP |
| Anderson Almeida Ferreira | Marcos André Gonçalves | Universidade Federal de Minas Gerais, Universidade Federal de Ouro Preto | BR | 27 | UFOP |
| Andrea Gomes Campos | Cláudia Martins Carneiro | Universidade Federal de Ouro Preto | BR | 30 | UFOP |
| Carlos Frederico M. C. Cavalcanti | Ricardo Augusto Rabelo Oliveira | Colorado State University, Defense Advanced Research Projects Agency, Ellipsis, Equinor (Norway), Federal University of São João del-Rei, Instituto Superior Técnico, Universidade Federal de Goiás, Universidade Federal de Minas Gerais, Universidade Federal de Ouro Preto, Universidade Feevale, University of California System, University of California, Los Angeles, University of Colorado Denver, University of Minho, Vale Technological Institute | BR, NO, PT, US | 18 | UFOP |
| Carlos Henrique Gomes Ferreira | Jussara Marques Almeida | Universidade Federal de Minas Gerais, Universidade Federal de Ouro Preto | BR | 25 | UFOP |
| Daniel Ludovico Guidoni | Leandro  Aparecido Villas | Universidade Estadual de Campinas (UNICAMP), Universidade Federal de Minas Gerais, Universidade Federal de Ouro Preto, Universidade Federal de São Carlos, Universidade de São Paulo, University of Ottawa | BR, CA | 54 | UFOP |
| Eduardo José da Silva Luz | Gladston Juliano Prates Moreira | Universidade Federal de Minas Gerais, Universidade Federal de Ouro Preto, Universidade Federal dos Vales do Jequitinhonha e Mucuri | BR | 58 | UFOP |
| Euler Horta Marinho | Fischer Ferreira | Universidade Federal de Itajubá, Universidade Federal de Minas Gerais, Universidade Federal do Ceará | BR | 6 | Fora da UFOP |
| Fernanda Sumika Hojo de Souza | Daniel Ludovico Guidoni | Brock University, Federal University of São João del-Rei, Universidade Estadual de Campinas (UNICAMP), Universidade Federal de Minas Gerais, Universidade Federal de Ouro Preto, University of Coimbra, University of Ottawa | BR, CA, PT | 49 | UFOP |
| Fernando Cortez Sica | Antônio Otávio Fernandes | Universidade Federal de Minas Gerais | BR | 1 | Fora da UFOP |
| Gladston Juliano Prates Moreira | Eduardo José da Silva Luz | Universidade Federal de Ouro Preto | BR | 58 | UFOP |
| Guilherme Tavares de Assis | Anderson Almeida Ferreira | Instituto de Física de São Carlos, Petrobras (Brazil), Union zur Förderung von Oel- und Proteinpflanzen e.V., Universidade Federal de Minas Gerais, Universidade Federal de Ouro Preto, Universidade Federal do Ceará, Universidade de São Paulo | BR, DE | 6 | UFOP |
| Guillermo Cámara Chávez | Arnaldo de Albuquerque Araújo | Centre National de la Recherche Scientifique, ESIEE Paris, Laboratoire d'Informatique Gaspard-Monge, Pôle de recherche et d'enseignement supérieur Université Paris-Est, Universidade Federal de Minas Gerais, École nationale des ponts et chaussées | BR, FR | 17 | Fora da UFOP |
| Gustavo Peixoto Silva | Marcone Jamilson Freitas Souza | Federal Center for Technological Education Celso Suckow da Fonseca, Federal Center for Technological Education of Minas Gerais, Universidade Federal Fluminense, Universidade Federal de Ouro Preto | BR | 6 | UFOP |
| Ivair Ramos Silva | Martin Kulldorff | Brigham and Women's Hospital, Harvard Pilgrim Health Care, Harvard University | US | 7 | Fora da UFOP |
| Jadson Castro Gertrudes | Vinícius Gonçalves Maltarollo | Universidade Federal de Minas Gerais, Universidade Federal do ABC, Universidade de São Paulo | BR | 10 | Fora da UFOP |
| José Romildo Malaquias | Carlos R. Lopes | Universidade Federal de Uberlândia | BR | 1 | Fora da UFOP |
| Joubert de Castro Lima | Celso Massaki Hirata | Instituto Tecnológico de Aeronáutica | BR | 9 | Fora da UFOP |
| Luiz Carlos Bambirra Torres | Antônio P. Braga | Universidade Federal de Juiz de Fora, Universidade Federal de Minas Gerais | BR | 48 | Fora da UFOP |
| Marco Antonio Moreira de Carvalho | André Luís Barroso Almeida | Instituto Federal de Educação, Ciência e Tecnologia de Minas Gerais, Universidade Federal de Ouro Preto | BR | 8 | UFOP |
| Pablo Luiz Araújo Munhoz | Luiz Satoru Ochi | Federal Center for Technological Education Celso Suckow da Fonseca, Federal Center for Technological Education of Minas Gerais, Universidade Federal Fluminense, Universidade Federal de Ouro Preto | BR | 9 | UFOP |
| Pedro Henrique Lopes Silva | Eduardo José da Silva Luz | Universidade Federal de Ouro Preto | BR | 25 | UFOP |
| Puca Huachi Vaz Penna | Marcone Jamilson Freitas Souza | Federal Center for Technological Education Celso Suckow da Fonseca, Federal Center for Technological Education of Minas Gerais, Universidade Federal Fluminense, Universidade Federal de Ouro Preto | BR | 18 | UFOP |
| Racyus Delano Garcia Pacífico | José Augusto M. Nacif | Rensselaer Polytechnic Institute, Universidad Francisco de Vitoria, Universidade Federal de Minas Gerais, Universidade Federal de Viçosa | BR, ES, US | 14 | Fora da UFOP |
| Rafael Alves Bonfim de Queiroz | Bernardo Martins Rocha | Universidade Federal de Juiz de Fora | BR | 15 | Fora da UFOP |
| Reinaldo Silva Fortes | Saul Emanuel Delabrida Silva | Universidade Federal de Ouro Preto, University of South Australia, Vale Technological Institute | AU, BR | 10 | UFOP |
| Ricardo Augusto Rabelo Oliveira | Mateus Coelho Silva | Instituto Federal de Educação, Ciência e Tecnologia de Minas Gerais, Universidade Federal de Ouro Preto, Universidade Federal do ABC, Vale Technological Institute | BR | 47 | UFOP |
| Rodrigo César Pedrosa Silva | Frederico Gadelha Guimarães | Universidade Federal de Minas Gerais, Universidade Federal de Ouro Preto | BR | 26 | UFOP |
| Rodrigo Geraldo Ribeiro | Samuel da Silva Feitosa | Instituto Federal de Educação, Ciência e Tecnologia de Santa Catarina, Universidade Federal da Fronteira Sul, Universidade Federal de Pelotas | BR | 18 | Fora da UFOP |
| Saul Emanuel Delabrida Silva | Ricardo Augusto Rabelo Oliveira | Colorado State University, Defense Advanced Research Projects Agency, Ellipsis, Equinor (Norway), Federal University of São João del-Rei, Instituto Superior Técnico, Universidade Federal de Goiás, Universidade Federal de Minas Gerais, Universidade Federal de Ouro Preto, Universidade Feevale, University of California System, University of California, Los Angeles, University of Colorado Denver, University of Minho, Vale Technological Institute | BR, NO, PT, US | 30 | UFOP |
| Tiago Garcia de Senna Carneiro | Gilberto Câmara | Instituto Nacional de Pesquisas Espaciais | BR | 7 | Fora da UFOP |
| Valéria de Carvalho Santos | Claudio Fabiano Motta Toledo | Universidade de São Paulo | BR | 7 | Fora da UFOP |
| Vander Luis de Souza Freitas | Eduardo José da Silva Luz | Universidade Federal de Ouro Preto | BR | 16 | UFOP |


## VISUALIZAÇÃO

- **apenas_decom**: 33 nós, 59 arestas -> `decom_rede_colaboracao_apenas_decom.gexf` / `.html`
- **apenas_ufop**: 526 nós, 910 arestas -> `decom_rede_colaboracao_apenas_ufop.gexf` / `.html`
- **todas**: 1986 nós, 2549 arestas -> `decom_rede_colaboracao_todas.gexf` / `.html`
