# Ofício, Ofício-Circular, Memorando, Circular

## Ofício (externo: outro órgão, prefeitura, ente federal)

| Parte | Classe usual | Conteúdo |
|---|---|---|
| Identificação | `Texto_Alinhado_Esquerda_Espaçamento_Simples_Maiusc` | `<strong>ofício Nº N/AAAA/SIGLA</strong>` (minúsculo no HTML; a classe põe em maiúsculas), vem do modelo |
| Local e data | `Texto_Alinhado_Direita` | `[Cidade] - [UF], DD de mês de AAAA.` (com hífen no ofício; confira no modelo) |
| Destinatário | `Texto_Alinhado_Esquerda_Espaçamento_Simples`, uma linha cada | `A Sua Excelência o Senhor` (Secretário de Estado, Procurador-Geral, autoridades) ou `Ao Senhor` · **NOME EM CAIXA ALTA** · Cargo · Órgão · endereço ou e-mail |
| Assunto | idem, com `<br />` antes | `<strong>Assunto: [assunto]</strong>`, obrigatório |
| Vocativo | `Texto_Justificado_Recuo_Primeira_Linha` | `Senhor Secretário,` / `Senhor Prefeito,`, confira o cargo |
| Corpo | `Texto_Justificado_Recuo_Primeira_Linha` | 1 a 8 parágrafos; ofícios longos numeram à mão |
| Fecho | idem | `Atenciosamente,` (inclusive a autoridades de mesmo nível) |
| Assinatura | `Tabela_Texto_Centralizado` | igual ao despacho; alguns modelos acrescentam o endereço do órgão no fim |

Aberturas: `Encaminho…` · `Em atenção ao [doc], ep. [ref], solicito…` · `Ao cumprimentá-lo cordialmente, …` / `Cumprimentando-o cordialmente, …` (ofícios mais longos).
Fecho de cortesia opcional antes de "Atenciosamente,": `Esta Secretaria permanece à disposição para os esclarecimentos que se fizerem necessários.`
No corpo, refira-se ao órgão do destinatário como "essa Secretaria" e ao próprio como "esta Secretaria"; "Vossa Excelência/Senhoria" é raro.

## Ofício-Circular

Igual ao ofício, com: identificação `Ofício-Circular Nº N/AAAA/SIGLA` sem negrito; destinatário coletivo ("Aos Senhores e às Senhoras" / **Titulares dos Órgãos…**); linha opcional `<strong>Referência:</strong> Processo SEI nº [processo].`; vocativo coletivo ("Senhores Titulares,"). Textos longos: parágrafos "1." a "N." à mão, intertítulos "**I – Tema.**" e citações de outros documentos com a fonte entre parênteses no fim.

## Memorando (interno, entre unidades)

| Parte | Classe | Conteúdo |
|---|---|---|
| Identificação | `Texto_Alinhado_Esquerda_Espaçamento_Simples_Maiusc` | `Memorando Nº N/AAAA/SIGLA` (com "Nº") |
| Local e data | `Texto_Alinhado_Direita` | `[Cidade]/[UF], DD de mês de AAAA.` |
| Destinatário | `Texto_Alinhado_Esquerda_Espaçamento_Simples` | `Ao Senhor` · **Nome** · Cargo |
| Assunto | idem, `<br />` antes | `<strong>Assunto: [assunto]</strong>` |
| Vocativo | `Texto_Justificado_Recuo_Primeira_Linha` | `<br />Senhor Coordenador,` |
| Corpo, fecho, assinatura | como no despacho | "Respeitosamente," ao superior; "Atenciosamente," aos demais |

## Circular (comunicado interno a servidores)

Sem destinatário nominal e sem data no topo.

```
[Texto_Centralizado]                      <strong>Circular</strong> N SIGLA
[Texto_Justificado]                       <strong>Assunto:</strong> <strong>[assunto]</strong>
[Texto_Justificado_Recuo_Primeira_Linha]  Senhores(as) Servidores(as),
[Texto_Justificado_Recuo_Primeira_Linha]  corpo; dados em linhas "<strong>Período:</strong> …", "<strong>Local:</strong> …"; listas em <ul><li>
[Texto_Justificado_Recuo_Primeira_Linha]  Atenciosamente,
[Tabela_Texto_Centralizado]               bloco de assinatura
[Texto_Justificado_Recuo_Primeira_Linha]  Em DD de mês de AAAA.
```

Confira que o número digitado no título é o número que o SEI atribuiu ao documento.
