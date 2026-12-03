# Integrações
Link: https://aizapzap.com.br/dashboard/integrations
Para quem: todos. O Google Agenda aparece para restaurante, salão / estúdio / box, profissional autônomo e creator; marca local vê um aviso de que ele não se aplica.

## Para que serve
Aqui ficam o Google Agenda e o passo a passo para usar o AIZapZap pelo Claude. No Google Agenda, cada profissional da equipe conecta a própria conta Google, e os atendimentos dele aparecem na agenda Google. A IA respeita os bloqueios que você fizer lá.

## Como usar
1. Cadastre antes os profissionais na página de Agenda, aba Equipe.
2. Volte a Integrações e, no cartão de cada profissional, clique para conectar o Google.
3. Na tela de permissões do Google, marque TODAS as caixas (ver e editar eventos).
4. Se aparecer um aviso de conexão expirada, clique em "Reconectar".
5. Para usar pelo Claude, siga o cartão "Administre sua conta com o Claude": cada passo tem o comando e um botão de copiar.

## Dúvidas comuns
- **A sincronização não funciona.** Provavelmente alguma caixa de permissão ficou desmarcada. Desconecte e conecte de novo marcando todas.
- **Vale nos dois sentidos?** Sim. Eventos criados, alterados ou cancelados no AIZapZap aparecem no Google, e bloqueios manuais no Google são respeitados pela IA.
- **Por que o botão está bloqueado?** Está disponível só no plano Pro, e não funciona no modo demonstração.
- **Por que não vejo profissionais?** Só aparecem os ativos. Sem eles a tela orienta a cadastrar na aba Agenda.
- **O que é a privacidade da agenda Google?** No Perfil você escolhe se o evento mostra só "Atendimento padrão" ou mais detalhes do cliente.
- **Qual plano do Claude eu preciso?** O plugin (App do Claude, VS Code, Terminal ou JetBrains) precisa de um plano pago do Claude (Pro ou superior). O conector do claude.ai funciona também no plano gratuito, que permite 1 conector personalizado: se já tiver outro, remova antes de adicionar o AIZapZap.
- **Como escolho o que o Claude pode fazer sozinho?** Em Configurações › Conectores, abra o AIZapZap. Em Permissões de ferramentas, escolha para cada ação Sempre permitir, Pedir aprovação ou Bloqueado. Ali também dá para desconectar.
- **Marca local tem integrações?** O Google Agenda não, porque não há agenda. O cartão do Claude aparece para todos.
- **Como conecto o Claude?** No cartão do Claude, escolha onde você usa o Claude: **App do Claude** (aba Code, o mais fácil), **VS Code** ou **Terminal ou JetBrains**. Em todos: adicione o plugin, faça login com `/mcp` (clique em Permitir no navegador) e rode `/aizapzap:configurar`. Sem instalar nada, também dá para usar numa conversa normal do claude.ai: aba **Conector (claude.ai)**, em Configurações › Conectores › Adicionar conector personalizado, com o endereço mostrado no cartão; na tela de acesso, que mostra Claude (app/claude.ai), só aprove se foi você que clicou em Conectar. Depois, numa conversa, clique em + (canto inferior esquerdo da caixa de mensagem), abra Conectores e ligue a chave do AIZapZap.

## Pelo Claude
Só pelo painel.

## English
Integrations offers the step-by-step to use AIZapZap from Claude Code or as a claude.ai custom connector (all businesses) and Google Calendar, connected per team member, with two-way sync and respect for manual blocks. It is a Pro feature and is shown to businesses that use scheduling. When authorizing on Google, check all permission boxes. The plugin (Claude app, VS Code, terminal or JetBrains) needs a paid Claude plan (Pro or higher); the claude.ai connector also works on the Free plan, which allows 1 custom connector. In a chat, click + (bottom left of the message box), open Connectors and turn on the AIZapZap toggle. Under Settings › Connectors › AIZapZap › Tool permissions, pick Always allow, Needs approval or Blocked for each action.
