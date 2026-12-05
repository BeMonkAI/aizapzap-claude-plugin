workspace "aizapzap-claude-plugin" "Modelo C4 do plugin público do AIZapZap para o Claude Code. Revisão de 2026-12-05." {

    !identifiers hierarchical

    model {
        owner = person "Dono do estabelecimento" "Configura e administra a conta AIZapZap conversando com o Claude."
        maintainer = person "Mantenedor MonkAI" "Edita skills e guia; abre PR na main."

        claude = softwareSystem "Claude Code / claude.ai" "Cliente da Anthropic que instala o marketplace, carrega skills e chama o MCP remoto." {
            tags "External"
        }

        github = softwareSystem "GitHub" "Hospeda o repo público; serve o marketplace (git) e raw.githubusercontent.com." {
            tags "External"
        }

        aizapzap = softwareSystem "AIZapZap (BeMonkAI/aizapzap)" "Painel, OAuth e servidor MCP em Supabase Edge Functions; dono das ferramentas (registry.ts)." {
            tags "External"
            mcp = container "MCP remoto" "Lista e executa as ferramentas do AIZapZap; OAuth; avisa plugin desatualizado." "Supabase Edge Function (Deno/TS)"
            panel = container "Painel web" "Telas descritas no guia; cartão de instalação do plugin." "React (Vercel)"
        }

        plugin = softwareSystem "aizapzap-claude-plugin" "Marketplace + plugin: skills, guia por tela e apontamento para o MCP remoto." {
            marketplace = container "Marketplace manifest" "Declara o plugin aizapzap e a origem ./plugins/aizapzap." "JSON (.claude-plugin/marketplace.json)"
            manifest = container "Plugin manifest" "Nome, autor, homepage; sem version (versiona pelo SHA)." "JSON (plugins/aizapzap/.claude-plugin/plugin.json)"
            mcpConfig = container "Config MCP" "URL do MCP (override AIZAPZAP_MCP_URL) e cabeçalho X-AIZapZap-Plugin-Version." "JSON (plugins/aizapzap/.mcp.json)"
            skillConfigurar = container "Skill configurar" "Configuração guiada passo a passo via status_da_conta." "Markdown (SKILL.md)"
            skillAjuda = container "Skill ajuda" "Responde só pelo guia, investiga a conta e abre chamado." "Markdown (SKILL.md)"
            guia = container "Guia por tela" "26 páginas + índice, molde fixo, seção English." "Markdown (skills/ajuda/guia/)"
            ci = container "CI version" "Recusa PR que muda plugins/ sem trocar a versão." "GitHub Actions (.github/workflows/version.yml)"
        }

        owner -> claude "Pede ajustes e tira dúvidas" "UI do Claude"
        owner -> aizapzap.panel "Conecta WhatsApp, plano, cobranças" "HTTPS"
        maintainer -> plugin "Abre PR na main" "git/HTTPS"
        claude -> github "Instala e atualiza o marketplace" "git/HTTPS"
        claude -> plugin.skillConfigurar "Carrega" "arquivo local"
        claude -> plugin.skillAjuda "Carrega" "arquivo local"
        plugin.skillAjuda -> plugin.guia "Lê a página da tela" "arquivo local"
        claude -> plugin.mcpConfig "Lê URL e cabeçalho" "arquivo local"
        claude -> aizapzap.mcp "Chama ferramentas com OAuth e cabeçalho de versão" "HTTPS/MCP streamable HTTP"
        aizapzap.mcp -> github "Lê a versão vigente da main (cache 10 min, timeout 3 s)" "HTTPS raw.githubusercontent.com"
        plugin.ci -> plugin.mcpConfig "Compara versão base x PR" "git diff"

        live = deploymentEnvironment "Produção" {
            deploymentNode "GitHub" "" "github.com" {
                deploymentNode "Repo público BeMonkAI/aizapzap-claude-plugin, branch main" "" "git" {
                    containerInstance plugin.marketplace
                    containerInstance plugin.manifest
                    containerInstance plugin.mcpConfig
                    containerInstance plugin.guia
                }
                deploymentNode "GitHub Actions" "" "ubuntu-latest" {
                    containerInstance plugin.ci
                }
            }
            deploymentNode "Máquina do usuário" "" "macOS/Windows/Linux" {
                deploymentNode "Claude Code (app, VS Code, terminal)" "" "cache de plugins ~/.claude" {
                    containerInstance plugin.skillConfigurar
                    containerInstance plugin.skillAjuda
                }
            }
            deploymentNode "Supabase" "" "projeto do AIZapZap" {
                containerInstance aizapzap.mcp
            }
        }
    }

    views {
        systemContext plugin "Contexto" {
            include *
            autoLayout lr
        }
        container plugin "Containers" {
            include *
            autoLayout lr
        }
        deployment * live "Deploy" {
            include *
            autoLayout lr
        }
        styles {
            element "External" {
                background #999999
                color #ffffff
            }
            element "Person" {
                shape Person
            }
        }
    }
}
