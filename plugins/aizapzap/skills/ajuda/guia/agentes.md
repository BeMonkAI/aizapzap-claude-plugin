# Agentes IA
Link: https://aizapzap.com.br/dashboard/agents
Para quem: todos. A função de agenda aparece só para quem trabalha com horários ou reservas (não para marca local).

## Para que serve
Escolhe o que a IA faz pelo seu negócio no WhatsApp e como ela fala. Você liga ou desliga cada função, ajusta tom e limites e testa a conversa antes de valer.

## Como usar
1. Em "O que a IA faz", defina o tempo de resposta (10, 30, 60 ou 120 segundos) e ligue ou desligue as funções: tirar dúvidas (e anotar pedidos), preferências do cliente, agenda ou reservas, passar pra você e receber opiniões.
2. Em "Dados do cliente", marque cada campo como obrigatório, opcional ou desabilitado (o nome é sempre obrigatório).
3. Em "Jeito de falar", defina tom, estilo, tamanho das respostas e regras próprias.
4. Em "Limites", escreva o que a IA pode e o que nunca deve responder.
5. Em "Testar", converse com a IA no chat de teste.
6. Clique em "Salvar Tudo".
7. Para a IA responder em grupos do WhatsApp (conexão por QR code, plano Negócio ou acima): no card "Responder em grupos", ligue a chave, clique em "Carregar grupos", marque o grupo e as pessoas que a IA atende nele e clique em "Salvar grupos". Esse card salva sozinho, fora do "Salvar Tudo".

## Dúvidas comuns
- **Como faço a IA parar de responder todo mundo?** Ligue o "Modo só registro", no topo da página, e clique em "Salvar Tudo". Desligar as funções não basta: a triagem e a proteção de escopo continuam respondendo. Com o modo ligado, a IA não responde ninguém e as conversas continuam gravadas (o que o cliente manda e o que você envia pelo número), para ler no painel e no Claude. Conversas de antes de ligar o modo não são importadas.
- **A IA responde em grupo do WhatsApp?** Só na conexão por QR code (a conexão oficial da Meta não tem grupo) e a partir do plano Negócio. Ela responde apenas às pessoas que você marcou no card "Responder em grupos", nunca começa conversa no grupo e não fala de dados pessoais ali (valores, cobranças, formulários, horários marcados): para isso, pede que a pessoa chame no privado. Mensagens de quem não está marcado não são lidas nem gravadas.
- **Marquei um grupo e ele sumiu depois de salvar.** Grupo sem nenhuma pessoa marcada não é salvo: marque quem a IA atende nele.
- **Uma pessoa do grupo aparece como "número oculto".** O WhatsApp não mostrou o número dela para a conexão, então ela não pode ser escolhida.
- **Respondi no grupo pelo celular e a IA parou.** É o esperado: quando você responde à mão, a IA pausa naquele grupo, como numa conversa individual.
- **O que é o tempo de resposta?** A espera da IA antes de responder. 30 segundos é o recomendado. 120 segundos dá prioridade à resposta humana.
- **O botão Salvar recusa com "Falta o contato".** Com "Passa pra você" ligado, é preciso um contato cadastrado na página WhatsApp. Cadastre ou desligue a função.
- **O que faz "Restaurar Padrões"?** Volta aos valores padrão, mas só vale depois de clicar em "Salvar Tudo".
- **Para que serve o "Avançado"?** Palavras que ajudam a IA a escolher a função certa e a saber quando passar a conversa para você (cliente irritado, urgente, prioridade alta).
- **Onde ensino a IA sobre meus produtos?** Na página de cardápio, serviços ou catálogo. A função de dúvidas tem um atalho para lá.
- **Existe um assistente de configuração?** Sim, o botão "Assistente" guia a configuração inicial.

## Pelo Claude
ver_agentes, configurar_agente e atualizar_ai_settings. Para a IA não responder ninguém: atualizar_ai_settings com record_only: true (ver_agentes mostra se está ligado em modo_so_registro). Triagem, proteção de escopo e estilo não se desligam por configurar_agente.
Grupos do WhatsApp: ver_agentes mostra os grupos e as pessoas escolhidos (ai_settings.group_replies) e configurar_grupos_whatsapp liga, desliga ou tira grupos e pessoas. Grupo ou pessoa nova só pelo painel, porque a lista vem da conexão do WhatsApp.

## English
AI Agents controls what the AI does on WhatsApp (answer questions, take orders, book, collect customer details, hand over to you, gather feedback) and how it speaks. You set tone and limits, test in a chat and then click Save All. Hand-over needs a contact set on the WhatsApp page. To stop the AI answering anyone, turn on Record-only mode (atualizar_ai_settings with record_only: true): turning every function off still leaves triage answering. On the QR code (Evolution) connection and the Business plan or above, the "Reply in groups" card lets the AI answer inside WhatsApp groups, only to the people you tick; it never starts a conversation there and keeps personal data out of the group (configurar_grupos_whatsapp turns it on or off and removes groups or people).
