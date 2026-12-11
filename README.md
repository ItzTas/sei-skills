# sei

Skill para redigir documentos no SEI (Sistema Eletrônico de Informações) pelo MCP do SEI. Instala
como plugin do Claude Code e também funciona em outros agentes que leem `SKILL.md`, como o
Antigravity.

| Skill | Para que serve |
|---|---|
| `sei:redacao` | Rascunhar, criar e revisar despacho, ofício, memorando, circular, nota técnica, parecer, relatório, termos e certidão. Também confere o estado do processo antes de enviar, concluir, atribuir, dar ciência ou assinar. |
| `sei:consulta` | Ler um processo pelo `IdProcedimento` quando o protocolo dá "Processo não encontrado", ler ou baixar um documento que dá "não encontrado via pesquisa", e saber por que uma árvore vazia não confirma nada. |

A skill escreve como os documentos recentes de quem está usando, e não como um manual genérico.
Antes do primeiro rascunho, ela lê 2 ou 3 documentos do mesmo tipo feitos pela pessoa ou pela
unidade e anota as classes CSS, o vocativo, o fecho e o bloco de assinatura. O rascunho segue esse
padrão. Quando as instruções do MCP do SEI não batem com o CSS da instalação (classes de numeração
automática que não existem, nomes de estilo sem acento), vale o CSS.

O que há em `skills/redacao/`:

- `SKILL.md`: o fluxo de trabalho, as marcas de IA que devem sair do texto, a checklist de revisão
  e as armadilhas do MCP;
- `tipos/`: o esqueleto de cada tipo de documento, em quatro arquivos (despacho; ofício, memorando e
  circular; nota técnica, parecer e relatório; termos, certidão, portaria e documentos curtos);
- `scripts/seihtml.py`: resume o HTML devolvido por `sei_ler_documento` em uma linha por parágrafo,
  com a classe de cada um. O HTML original tem centenas de milhares de caracteres por causa do
  brasão em base64, e ler o arquivo cru gasta contexto à toa.

## Requisitos

- Um MCP do SEI com as tools `sei_*` (ler documento, criar documento, editar seção etc.).
- Python 3 para o `seihtml.py`. O script só usa a biblioteca padrão.

## Segurança

O rascunho aparece no chat para aprovação antes de qualquer documento ser criado. Antes de enviar,
concluir, atribuir, dar ciência ou assinar, o agente relê o estado do processo e para se ver sinal
de que a ação já foi feita: um andamento duplicado fica no histórico do processo para sempre.
Assinar só acontece com pedido explícito para assinar aquele documento.

## Instalação

### Claude Code

Este repositório é ao mesmo tempo o plugin e o marketplace dele. Num checkout local:

```
/plugin marketplace add /caminho/para/sei-skills
/plugin install sei@sei
```

Pelo GitHub, troque o caminho por `ItzTas/sei-skills`.

### Antigravity (Gemini)

O Antigravity não instala plugins do Claude Code. Ele lê as pastas de skill direto do disco, então
copie a pasta da skill para a pasta de skills dele:

```
mkdir -p ~/.gemini/config/skills
cp -r skills/redacao ~/.gemini/config/skills/
```

Essa é a pasta global do app. Para valer só num projeto, use `.agents/skills/` dentro dele; na
Antigravity CLI, a pasta global é `~/.gemini/antigravity-cli/skills/`.

Depois de copiar, abra uma sessão nova: as skills só são lidas quando a sessão começa. O MCP do SEI
também precisa estar configurado no Antigravity. Lá a skill se chama só `redacao`, sem o prefixo
`sei:`.
