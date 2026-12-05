# 0001. Versionar o plugin pelo SHA do commit, sem `version` nos manifestos

Data: 2026-10-26 (descoberto na revisão de 2026-12-05). Status: aceito.

## Contexto
O plugin foi publicado com `version: 0.1.0`. Com a versão fixa, o Claude Code manteve os usuários no cache até a string mudar, e as correções do guia entre 23/10 e 26/10/2026 não chegaram a quem atualizou (`CLAUDE.md:7`).

## Decisão
`plugins/aizapzap/.claude-plugin/plugin.json` e `.claude-plugin/marketplace.json` não têm `version`. O Claude Code passa a versionar pelo SHA do commit, então todo merge na `main` chega a quem atualiza.

## Consequências
- `claude plugin validate .` emite 1 aviso ("No version specified"), esperado e aceito.
- A `main` vira o canal de release: qualquer commit nela é release. Isso torna a proteção da `main` um requisito de segurança (#40).
- Nada impede hoje que alguém reintroduza `version`; o gate automático está em #41.
