---
name: consulta
description: Use when reading an SEI process or document through the SEI MCP and the formatted protocol returns "Processo não encontrado", when sei_ler_documento or sei_baixar_anexo returns "Documento '...' não encontrado via pesquisa", when you have an IdProcedimento or a document's internal id instead of its number, or when sei_arvore_processo returns an empty list ({"documentos": [], "total": 0}).
---

# Consulta de processo e documento pelo id interno

Comportamento conferido no MCP `sei-rr` (mod-wssei) em dezembro de 2026.

## Protocolo e IdProcedimento

- `sei_consultar_processo(<protocolo formatado>)` devolve o `IdProcedimento` do processo. Exemplos: 37101.000530/2026.77 dá 24769556; 37101.000528/2026.06 dá 24767927.
- `sei_arvore_processo` aceita no parâmetro `protocolo_formatado` tanto o protocolo quanto o `IdProcedimento`. Com 24769556 a árvore vem normal, com os 7 documentos de 37101.000530/2026.77.
- Também funciona com processos de outras unidades. Os documentos restritos vêm com `podeVisualizarDocumento: "N"`.
- `sei_ler_documento` aceita o número SEI do documento (ex.: 22662498) e acha sozinho o id interno.

## Quando o protocolo dá "Processo não encontrado"

1. Peça ao usuário o `IdProcedimento` do processo ou os números SEI dos documentos.
2. Com o id, chame `sei_arvore_processo(<IdProcedimento>)`. Com os números, chame `sei_ler_documento(<número SEI>)` para cada um.
3. Não tente achar o id testando números vizinhos (veja abaixo).

## Documento "não encontrado via pesquisa"

O erro `Documento '<id>' não encontrado via pesquisa` não quer dizer que o documento não existe. Com `tipo_documento='auto'` (o padrão), `sei_ler_documento` tenta nesta ordem: o valor como número SEI, a busca no Solr e, por último, o valor como id interno de documento **interno**. O id interno de um documento **externo** (📎) não passa em nenhuma das três e dá esse erro, mesmo quando o id está certo.

O que funciona:

| Você tem | Documento | Chamada |
|---|---|---|
| id interno (da árvore, campo `id`) | externo PDF | `sei_ler_documento(id, tipo_documento='X')` |
| id interno | interno (HTML) | `sei_ler_documento(id, tipo_documento='I')` |
| número SEI (o que fica entre parênteses no `nome_composto` da árvore) | externo que não é PDF (planilha etc.) | `sei_baixar_anexo(número SEI)` |

- Com o tipo forçado, a ferramenta pula a resolução e usa o id direto. Exemplo: o id 26342561 (PDF) dá o erro em `auto` e abre com `tipo_documento='X'`.
- `sei_baixar_anexo` passa pela mesma resolução do `auto` e não aceita tipo. Com o id interno de um anexo ele dá o mesmo erro (27541500, uma planilha). Com o número SEI do mesmo anexo (25247647) ele baixa o arquivo, porque o número é consultado direto no banco, sem depender do Solr.
- `sei_ler_documento(id, tipo_documento='X')` num anexo que não é PDF responde "Documento externo não é PDF". Nesse caso, pegue o número SEI na árvore e use `sei_baixar_anexo`.
- Em `auto`, um id interno pode coincidir com o número SEI de outro documento, e a leitura devolve o documento errado, às vezes de outro processo. Quando você tem o id interno, force o tipo e confira o título do que voltou.

## Lista vazia não confirma nada

Um id que não é de processo, ou que não tem nada visível, devolve `{"documentos": [], "total": 0}` sem erro. A lista vazia não mostra que o processo existe, nem que ele está vazio.

## Por que não chutar ids vizinhos

A numeração é uma só para processos e documentos de todas as unidades. Os documentos do processo 24769556 vão de 24769578 a 24769635, e os ids no meio são de processos e documentos de outras unidades. Na busca por 37101.000531/2026.11 (o protocolo seguinte a 000530), os ids 24769557 a 24769560, 24769640, 24769645, 24769650, 24769655, 24769660 e 24769665 não levaram a ele. O 24769640 e o 24769660 eram de processos de outras unidades.

## Resultado grande

Quando a resposta de uma tool é grande, ela vai para um arquivo de tool-results. O de `sei_baixar_anexo` se decodifica assim:

```
jq -r '.result|fromjson|.base64' <arquivo> | base64 -d > <saida>
```
