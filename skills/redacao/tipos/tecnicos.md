# Nota Técnica, Parecer, Relatório, Checklist

Documentos técnicos variam mais entre unidades do que os de comunicação. **Calibre com 2 ou 3 do mesmo tipo e da mesma unidade antes de escrever.** O que segue é o denominador comum.

## Regras comuns

- **Identificação** digitada em `Texto_Centralizado`: `<strong>Nota Técnica</strong> N SIGLA`, `<strong>PARECER</strong> N/AAAA SIGLA`, `<strong>Relatório</strong> N SIGLA`. Alguns modelos trazem só o nome do tipo em `Texto_Centralizado_Maiusculas`.
- **Ficha de identificação** logo abaixo, rótulos em negrito e caixa alta, um por parágrafo (ou numa tabela): `<strong>PROCESSO SEI Nº:</strong>`, `<strong>INTERESSADO:</strong>`, `<strong>ASSUNTO:</strong>`, às vezes `<strong>REFERÊNCIAS:</strong>` (normas).
- **Títulos de seção** numerados à mão, em negrito, num parágrafo comum: `<strong>1. RELATÓRIO</strong>`, subseção `<strong>3.1. Título em caixa mista</strong>`, ou romano `<strong>I – Relatório</strong>`. Mantenha um único estilo de separador no documento e confira a sequência.
- **Corpo** em `Texto_Justificado_Recuo_Primeira_Linha` ou `Texto_Justificado` (siga a unidade).
- **Transcrição de lei ou cláusula** em `Texto_Citação` (se existir no CSS), com "(...)" para supressões e "(grifo nosso)" quando destacar.
- **Ementa** (pareceres) em `Texto_Ementa`: verbetes em CAIXA ALTA separados por ponto.
- **Alíneas** "a)", "b)" e incisos "I –" à mão. Listas soltas podem ir em `<ul><li>`.
- **Tabelas** para documentos analisados, achados ou valores; título da tabela em negrito no parágrafo anterior ("**Tabela 1** – …").
- **Valores e prazos** com extenso: "R$ 150.000,00 (cento e cinquenta mil reais)", "30 (trinta) dias". Siglas explicadas na primeira menção: "Comissão de Monitoramento e Avaliação (CMA)".
- **Tom** impessoal: "opina-se", "recomenda-se", "verifica-se", "conclui-se". Declare a natureza e os limites: "manifestação de caráter técnico-opinativo", "não examina aspectos jurídicos".
- **Data no fim**, depois da assinatura: `Em DD de mês de AAAA.` em `Texto_Justificado_Recuo_Primeira_Linha` (ou "data da assinatura eletrônica").

## Nota Técnica

```
**Nota Técnica** N SIGLA
ficha (PROCESSO SEI Nº / INTERESSADO / ASSUNTO)
**1. RELATÓRIO**            Trata-se de… / Em atendimento ao Despacho nº … (ep. [ref]), a presente nota técnica tem por finalidade…
**2. DOCUMENTOS ANALISADOS** a) [Documento] (ep. [ref]): descrição (fundamento legal entre parênteses).
**3. ANÁLISE**              3.1. … 3.2. Alcance e limite desta manifestação
**4. CONCLUSÃO E ENCAMINHAMENTO**   Ante o exposto, conclui-se que: a) …; b) … Pelo exposto, opina-se pelo encaminhamento dos autos à …
É a Nota Técnica.
**Elaborado por:**   bloco de assinatura do analista
**De acordo:**       bloco de assinatura da chefia
Em DD de mês de AAAA.
```

## Parecer

```
**PARECER** N/AAAA SIGLA            (subtítulo opcional: **__PARECER TÉCNICO DE …__**)
ficha ou tabela de identificação
EMENTA em Texto_Ementa              (pareceres jurídicos)
**I. RELATÓRIO** … É o relatório.
**II. FUNDAMENTAÇÃO** (um subtítulo por questão; citações em Texto_Citação)
**III. CONCLUSÃO**  Diante do exposto, opina-se pela … a) …; b) …
É o parecer.        (ou "É o Parecer Técnico.")
Encaminhem-se os autos à [unidade] para …
assinaturas em cascata: analista · chefia · "Acolho o presente parecer" + autoridade
```

Conclusões graves podem ir em **CAIXA ALTA e negrito**. Sem vocativo nem "Atenciosamente".

## Relatório

Sem modelo fixo. Comum: ficha com rótulos em negrito (**Objeto:**, **Processo SEI:**, **Valor:**, **Vigência:**), seções "**1. QUADRO DE …**" / "**2. CONSIDERAÇÕES**", tabela de acompanhamento (Item | Descrição | Fundamento | Documento SEI | Situação), proposta final "Por fim, sugere-se o encaminhamento deste relatório à …", fecho "Respeitosamente," ou "Submeto à apreciação superior.", data no fim.

## Checklist de acompanhamento

`Texto_Centralizado_Maiusculas` "Checklist" → título em negrito → **DADOS GERAIS** → tabela ITEM | DESCRIÇÃO | SIM | NÃO | N/A | OBSERVAÇÃO (observações-padrão: "SEI nº [ref]", "Não localizado nos autos por ocasião do acompanhamento", "Não aplicável") → **II – PENDÊNCIAS** (alíneas) → **III – SUGESTÃO DE ENCAMINHAMENTO** → "Submeto à apreciação e deliberação superior." → assinatura.
