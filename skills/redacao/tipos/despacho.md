# Despacho

Documento interno: vai a uma pessoa ou unidade do próprio órgão. Sem endereço postal. Curto: na maioria dos casos um único parágrafo de corpo.

## Esqueleto

| Parte | Classe usual | Conteúdo |
|---|---|---|
| Identificação | `Texto_Alinhado_Esquerda_Espaçamento_Simples_Maiusc` | `Despacho N/AAAA/SIGLA`, **sem "nº"**; vem do modelo |
| Local e data | `Texto_Alinhado_Direita` | `[Cidade]/[UF], DD de mês de AAAA.`, dia com 2 dígitos, mês minúsculo; vem do modelo |
| Destinatário (3 linhas) | `Texto_Alinhado_Esquerda` ou `…_Espaçamento_Simples` (siga a unidade) | `Ao Senhor` / `À Senhora` · **Nome** em negrito · cargo por extenso, sem sigla |
| Linha em branco | `Texto_Alinhado_Esquerda_Espaçamento_Simples` com `<br>` | (vazio) |
| Assunto (opcional) | `Texto_Alinhado_Esquerda_Espaçamento_Simples` | `<strong>Assunto: </strong>texto.`, omita se a unidade não usa; nunca deixe vazio |
| Vocativo | `Texto_Justificado_Recuo_Primeira_Linha` | `Senhor Secretário,` / `Senhora Coordenadora,` (cargo do destinatário) |
| Corpo | `Texto_Justificado_Recuo_Primeira_Linha` | 1 parágrafo; se houver 2 ou mais pedidos distintos, "1. ", "2. " à mão |
| Fecho | `Texto_Justificado_Recuo_Primeira_Linha` | `Atenciosamente,` · `Respeitosamente,` de subordinado a superior |
| Assinatura | `Tabela_Texto_Centralizado` | "(assinatura eletrônica)" · Nome · Cargo · ato de nomeação, **copie literalmente do usuário**: há quem use um parágrafo por linha (com itálico e negrito) e quem use um parágrafo só com `<br />` |

Parágrafos em branco (`&nbsp;`) entre vocativo, corpo e fecho: siga os documentos do próprio usuário.

## Aberturas do corpo

- `Encaminho o [Ofício nº N/AAAA/SIGLA], ep. [ref], para conhecimento e providências.`, a fórmula mais comum. Variantes do complemento: "e acompanhamento", "e adoção das providências cabíveis", "e encerramento do processo".
- `Encaminho o presente processo para conhecimento e providências.`, sem documento citado.
- `Em atenção ao [Despacho nº N/AAAA/SIGLA] ([ref]), [informo que… / solicito…]`
- `Em resposta ao [Despacho nº …] ([ref]), que encaminhou o [Ofício nº …] ([ref]), informo que…`
- `Restituo o processo, informando que a demanda foi devidamente atendida…`

Pedido de tramitação ao superior: `Solicito o encaminhamento deste processo à [SIGLA], para [finalidade], [conforme o item N do ofício, cujo prazo se encerra em DD de mês de AAAA].`

## Exemplo (assessor respondendo ao Secretário)

```html
<p class="Texto_Alinhado_Esquerda">Ao Senhor</p>
<p class="Texto_Alinhado_Esquerda"><strong>[Nome do Secretário]</strong></p>
<p class="Texto_Alinhado_Esquerda">Secretário de Estado de [Pasta]</p>
<p class="Texto_Alinhado_Esquerda_Espaçamento_Simples"><br /><strong>Assunto: </strong>[Assunto em uma frase].</p>
<p class="Texto_Justificado_Recuo_Primeira_Linha">Senhor Secretário,</p>
<p class="Texto_Justificado_Recuo_Primeira_Linha">1. Em resposta ao Despacho nº [N]/[AAAA]/[SIGLA] ([ref]), que encaminhou o Ofício nº [N]/[AAAA]/[SIGLA] ([ref]), informo que [o que foi feito].</p>
<p class="Texto_Justificado_Recuo_Primeira_Linha">2. Solicito o encaminhamento deste processo à [SIGLA], para [finalidade].</p>
<p class="Texto_Justificado_Recuo_Primeira_Linha">Respeitosamente,</p>
[bloco de assinatura copiado literalmente de um documento recente do usuário]
```

`[ref]` = HTML devolvido por `sei_gerar_referencia`. Listas de itens dentro de um despacho: parágrafos "a) …;" à mão, na classe do corpo (`Texto_Justificado_Recuo_Primeira_Linha`), o último terminado em ponto; ou `<ul><li>` se o usuário usa.
