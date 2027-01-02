# Arquitetura do aizapzap-claude-plugin

Última revisão: 2027-01-02 (ver [Drift](#drift-de-2026-12-05-a-2027-01-02)). Primeira: 2026-12-05 ( não havia `docs/architecture/` antes). Escopo: repo inteiro, foco `todos`, C4 até nível 2. Fonte da verdade do modelo: [`workspace.dsl`](workspace.dsl), validado com `structurizr/structurizr validate` (Docker) em 2026-12-05.

## Resumo executivo

O repo não tem código executável: é um marketplace do Claude Code com um plugin feito de 3 JSON, 2 skills em Markdown e um guia de 26 telas. As ferramentas vivem no MCP remoto do repo `BeMonkAI/aizapzap` ([ADR 0003](adr/0003-ferramentas-vivem-no-mcp-remoto.md)). Por isso os riscos são de **distribuição** e de **conteúdo**, não de runtime.

O ponto central: sem `version` nos manifestos ([ADR 0001](adr/0001-versionar-plugin-pelo-sha.md)), **todo commit na `main` é release** para todos os usuários, e o servidor ainda lê a versão vigente direto da `main` ([ADR 0002](adr/0002-cabecalho-de-versao-lido-pelo-servidor.md)). A `main` não tem proteção nem ruleset (medido), então o único gate (CI `version`) é opcional e um push direto troca a URL do MCP para todo mundo. Nenhum P0; 2 P1; 3 P2.

## Drift de 2026-12-05 a 2027-01-02

- **Estrutura: sem drift.** De `3a73d79` a `a6eef44` só mudaram 9 páginas do guia e o valor do cabeçalho de versão (`git diff --stat`). O `workspace.dsl` e os ADRs continuam valendo sem edição.
- **Conteúdo: 1 gap novo, P1 ([#55](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/55)).** README, skill `configurar` e várias páginas do guia negam ações que o MCP faz desde 20/11/2026 (enviar mensagem, cobrar, apagar respostas). A revisão de dezembro não viu: conferiu se as ferramentas citadas existem, não se as ações negadas também existem. Hoje as 62 citadas existem, e 45 das 117 do catálogo não aparecem no repo.
- **Roadmap de dezembro: nada fechado.** #40, #42 e #43 não começaram; #41 tem o PR #47 pronto e verde, e o verificador dele passa na `main` atual.
- **Não virou issue:** `secret_scanning` e push protection do repo estão desligados, mas a proteção de push por usuário já vale por padrão em repo público ([GitHub docs](https://docs.github.com/en/code-security/concepts/secret-security/push-protection), acesso 2027-01-02), e não há segredo aqui. Ganho pequeno.

## Scorecard

| Pilar | Nota | Evidência |
|---|---|---|
| Segurança | parcial | O README promete limites que o MCP não tem mais (`README.md:120-128`, #55). Sem segredo no repo (só a URL pública do MCP em `plugins/aizapzap/.mcp.json:5` e `README.md:75`); OAuth e código de uso único ficam no servidor (`README.md:78-88`). Mas a `main`, que é o canal de release, está desprotegida (`gh api .../branches/main/protection` → 404). |
| Confiabilidade | atende | Nada roda aqui. O aviso de versão degrada sozinho se o GitHub cair (timeout 3 s em `plugin_version.ts` do `aizapzap`). `claude plugin validate .` passa. |
| Escala | atende | Distribuição via git/GitHub; sem estado nem infraestrutura própria. |
| Operação | parcial | CI de versão existe (`.github/workflows/version.yml:12-21`), mas não é obrigatório e não valida as demais regras do `CLAUDE.md`; 6 branches mergeadas sobram no remoto. |
| Custo | atende | Zero infraestrutura própria (GitHub público). |
| Manutenibilidade (5S) | parcial | Guia se contradiz: `campanhas.md:28` ensina o que `README.md:125` nega (#55). Estrutura limpa e molde do guia seguido em 26 de 26 páginas, sem travessão; gates manuais para as regras e sem `LICENSE`. |

## Diagramas

### Contexto (C4 nível 1)

```mermaid
C4Context
  title Contexto: aizapzap-claude-plugin
  Person(owner, "Dono do estabelecimento", "Administra a conta conversando com o Claude")
  Person(maint, "Mantenedor MonkAI", "Edita skills e guia via PR")
  System(plugin, "aizapzap-claude-plugin", "Marketplace + plugin: skills, guia e apontamento do MCP")
  System_Ext(claude, "Claude Code / claude.ai", "Instala o plugin, carrega skills, chama o MCP")
  System_Ext(github, "GitHub", "Repo público, raw.githubusercontent.com")
  System_Ext(aiz, "AIZapZap (BeMonkAI/aizapzap)", "Painel, OAuth e MCP em Supabase")
  Rel(owner, claude, "Pede ajustes e tira dúvidas")
  Rel(owner, aiz, "WhatsApp, plano, cobranças", "HTTPS")
  Rel(maint, plugin, "Abre PR na main", "git")
  Rel(claude, github, "Instala e atualiza o marketplace", "git/HTTPS")
  Rel(claude, plugin, "Carrega skills e .mcp.json", "arquivo local")
  Rel(claude, aiz, "Chama ferramentas com OAuth", "HTTPS/MCP")
  Rel(aiz, github, "Lê a versão vigente da main", "HTTPS raw")
```

### Containers (C4 nível 2)

```mermaid
C4Container
  title Containers: aizapzap-claude-plugin
  System_Ext(claude, "Claude Code", "Cliente")
  Container_Ext(mcp, "MCP remoto", "Supabase Edge Function", "Ferramentas (registry.ts), OAuth, aviso de versão")
  System_Boundary(p, "aizapzap-claude-plugin (main)") {
    Container(mkt, "Marketplace manifest", "JSON", ".claude-plugin/marketplace.json")
    Container(man, "Plugin manifest", "JSON", "plugin.json, sem version")
    Container(cfg, "Config MCP", "JSON", ".mcp.json: URL + X-AIZapZap-Plugin-Version")
    Container(conf, "Skill configurar", "Markdown", "Configuração guiada")
    Container(ajuda, "Skill ajuda", "Markdown", "Dúvidas, diagnóstico, chamado")
    Container(guia, "Guia por tela", "Markdown", "26 páginas + índice")
    Container(ci, "CI version", "GitHub Actions", "Exige bump de versão em PR")
  }
  Rel(claude, mkt, "Lê")
  Rel(claude, conf, "Carrega")
  Rel(claude, ajuda, "Carrega")
  Rel(ajuda, guia, "Lê a página da tela")
  Rel(claude, cfg, "Lê URL e cabeçalho")
  Rel(claude, mcp, "Chama ferramentas", "HTTPS/MCP")
  Rel(mcp, cfg, "Lê versão na main (cache 10 min)", "HTTPS raw")
  Rel(ci, cfg, "Compara base x PR", "git diff")
```

### Deploy

Um ambiente só (produção = `main`, sem `development`). GitHub hospeda o repo e roda o CI; o Claude Code guarda a cópia em cache na máquina do usuário; o MCP roda no Supabase do AIZapZap. Detalhe na visão `Deploy` do [`workspace.dsl`](workspace.dsl).

## Inventário (Fase 1)

| Dimensão | Achado | Fonte |
|---|---|---|
| Atores | Dono do estabelecimento; mantenedor MonkAI; servidor do AIZapZap (leitor da versão) | `README.md:1-10`, `plugin_version.ts:8` (`BeMonkAI/aizapzap`) |
| Containers | 3 JSON, 2 skills, guia (26 páginas + `index.md`), 1 workflow | `find` no repo |
| Dados | Nenhum dado no repo; dado de cliente só via ferramentas do MCP | `plugins/aizapzap/skills/ajuda/SKILL.md:16-26` |
| Integrações | MCP remoto (62 ferramentas citadas nas skills e no guia, todas presentes no catálogo em 2027-01-02) | `skills/*/SKILL.md`, `BeMonkAI/aizapzap` `supabase/functions/mcp/registry.ts` |
| Deploy | GitHub público, branch `main`; sem `development`; CI só em `pull_request` | `.github/workflows/version.yml:2-4` |
| Segurança | OAuth com retorno restrito a `localhost`/`claude.ai`, código de e-mail no conector (servidor) | `README.md:78-88` |
| Escala | Não se aplica (sem runtime); aviso de versão com cache 10 min | `plugin_version.ts:29-41` |
| Fonte única | Versão do plugin: 1 fonte (`.mcp.json:7`), lida pelo CI e pelo servidor. URL do MCP: 2 cópias (`.mcp.json:5`, `README.md:75`) | grep |

### Parâmetros e config

| Nome | Definido em | Leitores | Default |
|---|---|---|---|
| `AIZAPZAP_MCP_URL` (env, opcional) | `plugins/aizapzap/.mcp.json:5` | Claude Code ao carregar o plugin (override de desenvolvimento) | URL de produção do Supabase |
| `X-AIZapZap-Plugin-Version` (cabeçalho) | `plugins/aizapzap/.mcp.json:7` | CI `version.yml:16-21`; servidor `plugin_version.ts`; `src/lib/claudePlugin.ts` (`aizapzap`) | `2026.12.26.3` em 2027-01-02 |

## Auditoria 5S (Fase 2)

| Senso | Achado | Evidência | Impacto |
|---|---|---|---|
| Seiri | Nada no repo errado; ferramentas corretamente no `aizapzap` | ADR 0003 | nenhum |
| Seiton | Estrutura padrão de marketplace (`.claude-plugin/`, `plugins/<nome>/`) | `claude plugin validate .` passa | nenhum |
| Seiketsu | O mesmo limite ("só pelo painel") dito de um jeito no README e de outro no guia | `README.md:120-128`, `configurar/SKILL.md:30`, `cobrancas.md:230` x `campanhas.md:28` | ajuda errada ao dono (P1, #55) |
| Seiso | 6 branches remotas com PR já mergeado; `delete_branch_on_merge=false` | ver #42 | confusão de leitura (P2) |
| Seiketsu | Molde do guia seguido em 26/26 páginas; 0 travessões em `plugins/` e `README.md`; nomes de arquivo do guia em pt, consistentes | grep 2026-12-05 | nenhum |
| Shitsuke | Gate só para versão; regras de `CLAUDE.md:7,13,14` sem checagem; check não obrigatório | `.github/workflows/version.yml` | regressão silenciosa (P2) |

**Mapa de renomeação:** vazio. Nenhum nome opaco, sem unidade ou com versão no nome foi encontrado; a convenção vigente (skills e guia em pt, commits e cabeçalhos em en) é coerente.

**Legado para remover:** as 6 branches de #42 (prova: PR MERGED de cada uma). Nenhum arquivo, env ou parâmetro sem leitor.

## Benchmark (Fase 3)

| Prática | Fonte (acesso 2026-12-05) | O que a indústria faz | Aplica aqui? |
|---|---|---|---|
| Proteção da branch de release | [OpenSSF Scorecard, Branch-Protection](https://github.com/ossf/scorecard/blob/main/docs/checks.md) | PR obrigatório, checks exigidos, sem force push, sem bypass de admin | Sim: `main` é o canal de release |
| Integridade da fonte | [SLSA Source requirements v1.2](https://slsa.dev/spec/v1.2/source-requirements) | Branch protegida, revisão e testes antes de avançar a branch | Sim, nível básico |
| Validação de manifesto | [Claude Code plugins reference](https://code.claude.com/docs/en/plugins-reference), [plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces) | `claude plugin validate` checa sintaxe, campos e entradas do marketplace; ausência de `version` é aviso | Sim, no CI; o aviso de `version` é aceito (ADR 0001) |
| Licença em repo público | [OpenSSF Scorecard, License](https://github.com/ossf/scorecard/blob/main/docs/checks.md) | Arquivo `LICENSE` na raiz | Sim |
| Apagar branch após merge | [GitHub docs](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-the-automatic-deletion-of-branches) | "Automatically delete head branches" ligado | Sim |
| Workflows perigosos | [OpenSSF Scorecard, Dangerous-Workflow](https://github.com/ossf/scorecard/blob/main/docs/checks.md) | Evitar `pull_request_target` com checkout do PR | Já atende: workflow usa `pull_request` |

## Gaps (Fase 4)

| # | Lente | Risco | Evidência | Sev. | Recomendação | Esforço |
|---|---|---|---|---|---|---|
| [#40](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/40) | segurança | Push direto na `main` troca a URL do MCP (e o destino do OAuth) para todos que atualizam, sem passar no CI | `branches/main/protection` 404; `.mcp.json:5`; ADR 0001 | P1 | Ruleset: PR + check `version` obrigatórios, sem force push | P |
| [#55](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/55) | segurança | O dono instala confiando que o Claude não envia, não cobra e não apaga; e a ajuda diz "só pelo painel" para o que o Claude faz | `README.md:120-128`; `configurar/SKILL.md:30`; `cobrancas.md:230`; `fila.md:24` | P1 | Corrigir os textos pelo catálogo de produção ([OWASP LLM06](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), acesso 2027-01-02) | P |
| [#41](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/41) | código | `version` reintroduzido congela usuários no cache; JSON quebrado; travessão e molde regridem | `version.yml:12-21`; `CLAUDE.md:7,13,14` | P2 | Job de validação no CI | P |
| [#42](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/42) | código | Branches mergeadas confundem quem lista trabalho em aberto | 6 branches, PRs MERGED | P2 | Auto-delete + apagar as 6 | P |
| [#43](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/43) | código | Repo público sem licença | `licenseInfo: null`; aviso do `claude plugin validate` | P2 | Adicionar `LICENSE` | P |

Observado e não aberto como issue (sem risco que justifique): a URL do MCP aparece em 2 lugares (`.mcp.json:5` e `README.md:75`); a checagem de nomes de ferramentas contra o `registry.ts` é manual (0 ausentes em 2027-01-02).

## Roadmap (Fase 5)

Issues abertas com as prioridades padrão da skill, sem confirmação do usuário (execução mensal sem supervisão).

| Etapa | Melhoria | Lente | Sev. | Esforço | Depende de | Repo |
|---|---|---|---|---|---|---|
| 1. Contenção | nenhum P0 encontrado | | | | | |
| 2. Fundação ([épico #44](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/44), até 2027-01-29) | [#40](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/40) proteger `main` | segurança | P1 | P | | este |
| 2. Fundação | [#55](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/55) corrigir o que o Claude faz e não faz | segurança | P1 | P | | este |
| 2. Fundação | [aizapzap#1232](https://github.com/BeMonkAI/aizapzap/issues/1232) mesmo problema no servidor | segurança | P1 | P | | `aizapzap` |
| 3. Evolução ([épico #45](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/45), até 2027-03-31) | [#41](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/41) validar manifestos e guia no CI | código | P2 | P | #40 (para virar obrigatório) | este |
| 3. Evolução | [#42](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/42) apagar branches mergeadas | código | P2 | P | | este |
| 3. Evolução | [#43](https://github.com/BeMonkAI/aizapzap-claude-plugin/issues/43) adicionar `LICENSE` | código | P2 | P | | este |

## O que ficou sem medição

- Número de usuários com plugin desatualizado e uso real das skills: só o servidor do AIZapZap tem (logs do MCP); não acessado nesta revisão.
- Quantas contas usam o override `AIZAPZAP_MCP_URL`: invisível ao repo; presumido só desenvolvimento `[inferido]`.

## ADRs

- [0001. Versionar o plugin pelo SHA do commit](adr/0001-versionar-plugin-pelo-sha.md)
- [0002. Cabeçalho de versão lido pelo servidor](adr/0002-cabecalho-de-versao-lido-pelo-servidor.md)
- [0003. Ferramentas vivem no MCP remoto](adr/0003-ferramentas-vivem-no-mcp-remoto.md)
