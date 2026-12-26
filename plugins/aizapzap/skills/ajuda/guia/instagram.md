# Instagram
Link: https://aizapzap.com.br/dashboard/instagram
Para quem: todos os tipos de negócio, nos planos Negócio e Rede.

## Para que serve
Conecta o Instagram do negócio para a IA responder as mensagens do Direct. A IA usa as mesmas configurações da página WhatsApp: nome do atendente, tom e horários. Com a conta conectada, a seção Comentários mostra os comentários dos posts para você responder ou descartar. Se quiser, a mesma IA também responde os comentários.

## Como usar
1. Salve antes a página WhatsApp, porque o Instagram aproveita essas configurações.
2. Entre em Instagram e clique em "Conectar Instagram".
3. Autorize a conta na janela que abre.
4. Quando conectar, aparece o @ da conta. Para sair, use "Desconectar".
5. Abaixo do @ fica a seção Comentários, com as abas Pendentes, Respondidos e Descartados.
6. Para responder, escreva na caixa do comentário (até 300 caracteres) e clique em "Responder". A resposta é publicada no próprio post, à vista de todos.
7. Para responder em particular, clique em "Responder no Direct". A pessoa recebe a mensagem no Direct e nada aparece no post.
8. Para tirar um comentário dos pendentes sem responder, clique em "Descartar". Isso não apaga o comentário no Instagram.
9. Para a IA cuidar dos comentários, vá em "IA nos comentários" e escolha: Desligado (padrão), Sugerir (a IA escreve e você aprova, edita ou descarta) ou Automático (a IA publica a resposta no post).
10. Em "Assuntos que a IA não responde", inclua o que deve ficar só com você, por exemplo reclamação.
11. Em "Assuntos para responder no Direct", inclua o que a IA deve tratar em particular, por exemplo preço ou orçamento. Se quiser, ligue o aviso "Te chamamos no Direct!", publicado no post depois da mensagem.
12. Clique em "Salvar respostas da IA".

## Dúvidas comuns
- **Por que aparece "Ver planos"?** A conexão está disponível nos planos Negócio e Rede, e não durante o período de teste gratuito.
- **Quem pode conectar?** Só o administrador do estabelecimento.
- **A conexão expirou.** A tela mostra "Conexão expirada, conecte de novo". Basta conectar outra vez.
- **A janela de autorização não abriu.** O painel tenta continuar na mesma aba se o navegador bloqueou a janela.
- **Dá para configurar a IA só do Instagram?** Não, ela segue a configuração da página WhatsApp.
- **Os comentários não aparecem.** Só chegam os comentários feitos depois da conexão com a permissão de comentários. Se você conectou antes dessa função existir, desconecte e conecte de novo.
- **Apareceu "Este comentário já foi respondido ou descartado".** Outra pessoa da equipe (ou o Claude) já cuidou dele. A lista atualiza sozinha depois da ação.
- **Apareceu "a resposta pode ter sido publicada".** O Instagram não confirmou a tempo. Confira no post antes de tentar de novo; o painel não publica a mesma resposta duas vezes.
- **Não aparece "Responder no Direct".** O Instagram só aceita essa mensagem até 7 dias depois do comentário, e uma por comentário. Depois disso, responda no post.
- **A pessoa não viu a mensagem no Direct.** Se ela não segue a sua conta, a mensagem chega em Solicitações.
- **O que acontece depois da mensagem no Direct?** Quando a pessoa responder, a IA segue a conversa como em qualquer Direct. Até lá, não dá para mandar outra mensagem.
- **O mesmo assunto está nas duas listas.** Vale a de assuntos que a IA não responde.
- **Quantos comentários a IA responde por dia?** Até 30 no Negócio e 150 no Rede. Sugestão também conta. Isso não gasta a franquia do WhatsApp, e no período de teste a IA não responde comentários.
- **Liguei a IA e os comentários antigos continuam lá.** Ela só trata os que chegarem depois de ligar. Respostas dentro da conversa de outro comentário também ficam para você.
- **Está no Automático e a resposta ficou como sugestão.** Quando tem dúvida, a IA pede a sua aprovação: por exemplo, resposta com telefone ou link, pessoa que a equipe já está atendendo no Direct ou pergunta que ela não sabe responder.
- **A IA registra pedido ou reserva pelo comentário?** Não. Ela convida a pessoa a chamar no Direct.
- **Dá para curtir um comentário?** Não. A conexão usada pelo AIZapZap não permite curtir. Curta pelo aplicativo do Instagram.

## Pelo Claude
- `ver_conversas` com canal instagram e `responder_direct`: lê e responde o Direct (uma resposta por vez, até 300 caracteres, até 24 horas depois da última mensagem do cliente).
- `ver_comentarios_instagram`: lista os comentários (pendentes, respondidos, descartados ou todos), com a sugestão da IA quando houver.
- `responder_comentario_instagram`: publica uma resposta pública a um comentário, com o texto que você aprovou, até 300 caracteres. Com `onde` direct, manda uma mensagem privada para quem comentou.
- `descartar_comentario_instagram`: tira o comentário dos pendentes sem responder.
- `configurar_comentarios_instagram`: escolhe o modo da IA nos comentários (desligado, sugerir ou automático) os assuntos que ela não responde, os que vão para o Direct e o aviso no post.
- Conectar e desconectar a conta é só pelo painel.

## English
The Instagram page connects your business account so the AI answers Direct messages, using the same settings as the WhatsApp page. It is available on the Negócio and Rede plans (not during the free trial) and only the admin can connect. Once connected, the Comments section lists comments on your posts: reply (a public reply of up to 300 characters, posted on the post itself) send one private Direct message per comment (up to 7 days after it), or dismiss them. The AI can also handle comments: Off (default), Suggest (you approve) or Automatic (it posts the reply), with topics it must not answer, topics it answers on Direct and a daily limit (30 on Negócio, 150 on Rede). It only handles comments received after you turn it on. Liking comments is not possible through this connection. Accounts connected before this feature must reconnect to receive comments. Through Claude: ver_comentarios_instagram, responder_comentario_instagram, descartar_comentario_instagram and configurar_comentarios_instagram, plus ver_conversas and responder_direct for Direct messages.
