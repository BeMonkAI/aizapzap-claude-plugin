# 0003. Ferramentas vivem no MCP remoto; o plugin só traz skills, guia e apontamento

Data: descoberto na revisão de 2026-12-05. Status: aceito.

## Contexto
O AIZapZap é usado tanto pelo plugin do Claude Code quanto como conector no claude.ai (README.md:67-82). Duplicar ferramentas no plugin criaria duas fontes.

## Decisão
As ferramentas ficam em `supabase/functions/mcp/registry.ts` no repo `BeMonkAI/aizapzap` e chegam ao usuário com o deploy de lá (`CLAUDE.md:3`). Este repo só tem `plugins/aizapzap/.mcp.json` (URL, com override `AIZAPZAP_MCP_URL` para desenvolvimento) e as skills `configurar` e `ajuda` em Markdown.

## Consequências
- Não há código executável neste repo: o risco é de conteúdo (guia desatualizado, nome de ferramenta errado) e de distribuição (`main`).
- As skills citam nomes de ferramentas (`plugins/aizapzap/skills/configurar/SKILL.md:18-22`, `plugins/aizapzap/skills/ajuda/SKILL.md:20-35`). Em 2026-12-05 todos os 17 nomes citados existem no `registry.ts`; a checagem é manual.
- O guia descreve a produção (`origin/main` do `aizapzap`), não o `development`.
