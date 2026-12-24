---
title: 🔝 Top 10 tópicos
description: Os 10 tópicos com mais notas
tags:
  -
---

## Top 10 [Tópicos](/tags/)

<!-- QueryToSerialize: 
TABLE WITHOUT ID elink("tags/" + replace(string(t), "#", ""), replace(string(t), "#", "")) as "Tópicos",
count AS "Contagem" 
WHERE !draft
AND !contains(file.folder,"gemini-scribe")
AND !contains(file.folder,"private")
AND !contains(file.name,"index")
FLATTEN tags AS tag FLATTEN lower(string(tag)) AS t 
GROUP BY t 
FLATTEN length(rows.file.link) as count 
SORT count DESC, t ASC
LIMIT 10 -->
<!-- SerializedQuery: TABLE WITHOUT ID elink("tags/" + replace(string(t), "#", ""), replace(string(t), "#", "")) as "Tópicos", count AS "Contagem" WHERE !draft AND !contains(file.folder,"gemini-scribe") AND !contains(file.folder,"private") AND !contains(file.name,"index") FLATTEN tags AS tag FLATTEN lower(string(tag)) AS t GROUP BY t FLATTEN length(rows.file.link) as count SORT count DESC, t ASC LIMIT 10 -->

| Tópicos                                                                         | Contagem |
| ------------------------------------------------------------------------------- | -------- |
| [python](tags/python)                                                           | 80       |
| [didatica](tags/didatica)                                                       | 36       |
| [excalidraw](tags/excalidraw)                                                   | 31       |
| [teologia/escatologia](tags/teologia/escatologia)                               | 31       |
| [diagrama](tags/diagrama)                                                       | 28       |
| [banco-de-dados](tags/banco-de-dados)                                           | 26       |
| [formação](tags/formação)                                                       | 26       |
| [inteligencia-artificial/ferramentas](tags/inteligencia-artificial/ferramentas) | 26       |
| [webdesign](tags/webdesign)                                                     | 26       |
| [senac](tags/senac)                                                             | 25       |

<!-- SerializedQuery END -->
