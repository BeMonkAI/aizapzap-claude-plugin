# 0002. Versão do plugin em cabeçalho HTTP com data, lida pelo servidor na `main`

Data: descoberto na revisão de 2026-12-05. Status: aceito.

## Contexto
O plugin não se atualiza sozinho (README.md:134). Sem `version` (ADR 0001), o servidor precisa de outra forma de saber se o cliente está desatualizado.

## Decisão
`plugins/aizapzap/.mcp.json:7` envia `X-AIZapZap-Plugin-Version: AAAA.MM.DD[.n]`. O servidor do AIZapZap (`supabase/functions/_shared/mcp/plugin_version.ts:8` no repo `BeMonkAI/aizapzap`) lê o mesmo campo no arquivo da `main` via `raw.githubusercontent.com`, com cache de 10 min por isolate e timeout de 3 s, e compara. O CI (`.github/workflows/version.yml:12-21`) recusa PR que muda `plugins/` sem trocar a data.

## Consequências
- Contrato público entre dois repos: renomear o cabeçalho ou mover o arquivo exige expand/contract nos dois lados.
- O check só roda em `pull_request`; sem proteção da `main` (#40), um push direto pula o gate.
- Indisponibilidade do GitHub degrada só o aviso de versão (timeout 3 s), não as ferramentas.
