---
name: redacao
description: Use when drafting, creating or editing a document in SEI (Sistema Eletrônico de Informações): despacho, ofício, memorando, circular, nota técnica, parecer, relatório, termo de ciência/encerramento, certidão; or when about to write HTML for sei_criar_documento / sei_editar_secao. Also use before any SEI action that changes state (enviar, concluir, assinar, atribuir, dar ciência).
---

# Redação no SEI

## Princípio

**Escreva como os documentos recentes do próprio usuário, não como o guia genérico.** Ordem de autoridade, da maior para a menor: documentos do próprio usuário > da unidade dele > do gabinete da secretaria > este guia > instruções do servidor MCP > manual de redação geral. Quando duas fontes do mesmo nível divergem (espaçamento, "nº" ou "n.º", forma de citar), siga a do usuário e não normalize. O guia de estilos do MCP (`sei_estilos` e as instruções do servidor) foi feito para outra instalação do SEI e erra em pontos centrais (tabela abaixo).

## Onde as instruções do MCP erram

| O MCP manda | O que fazer |
|---|---|
| `Paragrafo_Numerado_Nivel1`, `Item_Nivel1..4`, `Item_Alinea_Letra`, `Item_Inciso_Romano`, "nunca numerar à mão" | Use uma classe **só se ela existir no CSS** do documento (`seihtml.py --css`). Onde não existe, numere à mão: "1. " no início do parágrafo, títulos "**1. RELATÓRIO**" em negrito, alíneas "a) ", incisos "I – ". |
| Nomes como `Texto_Alinhado_Esquerda_Espacamento_Simples`, `Citacao` | Use o nome **exato** do CSS; pode ter acento (`…_Espaçamento_Simples`, `Texto_Citação`, `Texto_Mono_Espaçado`). |
| Âncora `ancoraSei interessadoSeiPro` no destinatário | Só se os documentos locais usarem. Padrão: três linhas em texto, "Ao Senhor" / **Nome** / Cargo por extenso. |
| Signatário em `Texto_Centralizado_Maiusculas` + cargo em `Texto_Centralizado` | Copie **literalmente** o bloco de assinatura de um documento recente do próprio usuário (em geral `Tabela_Texto_Centralizado`: "(assinatura eletrônica)" / nome / cargo / ato de nomeação). Existem dois formatos, um parágrafo por linha ou um parágrafo só com `<br />`; mantenha o do usuário, com ênfases e grafia ("nº"/"n.º") dele. |

Valem para todo tipo: alíneas e itens numerados à mão usam a **mesma classe do corpo**; quantidades, valores e prazos levam extenso ("2 (dois) notebooks", "R$ 1.000,00 (mil reais)", "30 (trinta) dias"); siglas são explicadas na primeira menção.

## Marcas de IA: o que cortar e o que manter

Não rode o humanizer inteiro: ele apagaria o registro formal, que é o padrão da casa. Aplique só isto:

| Corte sempre | Mantenha (é o registro oficial, não marca de IA) |
|---|---|
| Travessão "—" em frase. Use vírgula, dois-pontos, parênteses ou ponto. | Meia-risca "–" onde a casa usa: incisos "I – ", "Tabela 1 – título", "Nome da unidade – SIGLA". |
| Adjetivos e advérbios de ênfase vazia: "crucial", "fundamental", "robusto", "significativamente", "de suma importância". | Fórmulas impessoais: "Ressalta-se que", "Registra-se, ainda,", "Diante do exposto", "Solicita-se". |
| "Não apenas… mas também", trincas de adjetivos ou de exemplos só pelo ritmo. | Fórmulas fixas de abertura e fecho ("Encaminho…, para conhecimento e providências.", "É o parecer."). |
| Gerúndio de comentário no fim da frase ("…, evidenciando o compromisso com…"). | Voz passiva e sujeito institucional ("esta Secretaria", "essa Unidade"). |
| Negrito espalhado, emoji, aspas curvas decorativas. | Negrito onde a casa usa: rótulos, nº de instrumento, conclusão grave. |
| Frase de encerramento que só resume o que já foi dito. | Fecho de cortesia curto do ofício ("Esta Secretaria permanece à disposição…"). |

## Fluxo

1. **Calibrar** (uma vez por sessão, antes do primeiro rascunho):
   - Descubra a unidade atual: a sigla aparece em `dadosAbertura` dos processos de `sei_listar_processos` e em `infra_unidade_atual` nos links dos documentos lidos. Na dúvida, pergunte.
   - Descubra o usuário: o MCP não tem "quem sou eu". Busque a sigla da unidade em `sei_pesquisar_processos` e veja quem gera os documentos recentes dela (`nomeUsuarioGerador`). Na primeira vez, **confirme o nome com o usuário** antes de copiar a assinatura. Não use o rodapé "Criado por" (traz CPF).
   - Ache 2 ou 3 documentos recentes **do mesmo tipo** gerados pelo usuário; complete com outros da unidade e do gabinete da secretaria.
   - Leia com `sei_ler_documento(..., formato="html")` e passe o arquivo salvo por `python3 -I scripts/seihtml.py` (`--css` lista as classes disponíveis; `--raw TRECHO` mostra o HTML original em volta de um trecho, útil para copiar o bloco de assinatura). Anote: classes, destinatário, vocativo, espaçamento, fecho, forma de citar, bloco de assinatura, linha de data.
2. **Esqueleto do tipo**: leia só o arquivo do tipo em `tipos/` (`despacho.md`, `oficio-memorando-circular.md`, `tecnicos.md`, `termos.md`). Onde o arquivo e os documentos locais divergirem, vale o local.
3. **Rascunho no chat**, legível, com a classe de cada parágrafo. Espere aprovação.
4. **Criar**: `sei_pesquisar_tipos_documento` → `sei_criar_documento` → `sei_listar_secoes`. Identificação ("Despacho N/AAAA/SIGLA") e data costumam vir **pré-preenchidas pelo modelo**: não duplique. Depois `sei_editar_secao`. Para citar documentos, gere os links com `sei_gerar_referencia`.
5. **Conferir**: releia o documento criado (html + `seihtml.py`) e passe a checklist abaixo.

## Ações que mudam estado

Antes de `sei_enviar_processo`, `sei_concluir_processo`, `sei_atribuir_processo`, `sei_dar_ciencia`, assinar ou registrar andamento:

1. Releia o estado **agora** (`sei_consultar_processo`, `sei_listar_unidades_processo`, `sei_listar_assinaturas`).
2. Se houver sinal de que já foi feito (processo já aberto na unidade de destino, documento já assinado, já atribuído), **pare e pergunte**, dizendo o que viu.
3. Assinar exige pedido explícito para assinar aquele documento. "Pode mandar" não autoriza assinar.

Andamento não se apaga: um envio duplicado fica no histórico para sempre.

## Checklist de revisão (erros reais vistos nos documentos)

- Ano ou data truncados/errados no ato de nomeação ("de 25 de maio de 202").
- Data repetida no corpo quando o modelo já a traz; "Assunto:" vazio.
- Texto reaproveitado de outra unidade ou tipo ("este Núcleo…" num documento de outra unidade).
- Vocativo que não bate com o destinatário ("Senhor Secretário," a um prefeito).
- Numeração manual que pula ou repete ("a, d, c"; duas seções "IV").
- Placeholder do modelo sem preencher ("Digite aqui a Ementa", "Local, ___ de ___").
- Quebras de linha no meio do parágrafo (texto colado) e parágrafos sem classe.
- "n°" com símbolo de grau: use "nº".
- Sobrenome ou cargo do destinatário/coassinante divergente do documento de origem.

## Armadilhas do MCP

- `sei_ler_documento` em html devolve centenas de milhares de caracteres (brasão em base64); o harness salva em arquivo. Nunca leia o arquivo cru: use `scripts/seihtml.py`.
- **"Processo não encontrado" para processo que existe.** `sei_consultar_processo` e `sei_arvore_processo` às vezes não acham um processo pelo número (com ponto, hífen ou só dígitos), enquanto outros abrem normalmente. Ele abre pelo **IdProcedimento** (id interno), passado no mesmo parâmetro: `sei_arvore_processo(protocolo_formatado="24265411")`. Para achar o id: `sei_pesquisar_processos(palavras_chave="<número do processo>")` traz documentos de **outros** processos que citam o número; leia um deles com `sei_ler_documento` e o link do número tem `id_protocolo=<id>`. Também dá para buscar pela especificação (nome do interessado, "Emenda nº 38/2026"). Não conclua que o número está errado antes de tentar o id.
- `sei_pesquisar_processos`: `pagina` é **deslocamento por item** (`pagina=50` começa no 51º resultado), não número de página. `data_inicio`/`data_fim` não filtram pela data do documento. Busca com aspas ou acento pode voltar 0 mesmo havendo documentos; tente sem.
- Os resultados de busca trazem CPF em `siglaUsuarioGerador`: nunca o copie para texto.
