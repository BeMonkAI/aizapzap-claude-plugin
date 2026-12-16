# Campanhas
Link: https://aizapzap.com.br/dashboard/campaigns
Para quem: todos.

## Para que serve
Envia mensagens de campanha para clientes que aceitaram receber novidades. Você cria a mensagem, vê quem vai receber, agenda e acompanha o envio. O canal é o WhatsApp conectado, ou e-mail quando está disponível.

## Como usar
1. Conecte o WhatsApp antes. Sem conexão, a tela pede para ir à página WhatsApp.
2. Em "Nova campanha", dê um nome (só para você) e escreva a mensagem. Use {nome} para o primeiro nome do cliente.
3. Se quiser, adicione 1 link, uma imagem ("Imagem (opcional, arte do Estúdio de marca)": uma arte de [Minha marca](minha-marca.md) ou uma foto do seu Catálogo) e até 2 botões de link.
4. No WhatsApp, você pode escolher um formulário em "Formulário (opcional)". Cada cliente recebe o próprio link: no fim da mensagem no QR Code, ou no botão "Responder formulário" na conexão oficial. Só aparecem formulários ativos que o cliente responde pelo link ("Link (página com as perguntas)"); com formulário, a mensagem não leva link próprio e cabe só 1 botão. Veja [Formulários](formularios.md).
5. Filtre o público: pediu nos últimos N dias, sem pedir há N dias, mínimo de pedidos, mínimo de pontos. Clique em "Ver público".
6. Escolha "Salvar rascunho" ou "Agendar envio" (vazio significa agora).
7. Acompanhe no "Histórico": enviadas, falharam, puladas, com Pausar, Retomar e Cancelar.

## Dúvidas comuns
- **Quem recebe?** Só quem aceitou novidades e já conversou com você. Quem responde SAIR para de receber na hora.
- **Qual o risco do QR Code?** A conexão por QR Code não é oficial e campanhas por ela podem bloquear seu número. Ela exige aceitar um termo de risco (só o administrador aceita) e tem limite diário baixo que cresce a cada dia.
- **E na API oficial?** A mensagem vira um modelo enviado para aprovação da Meta antes do envio, e a Meta cobra cada mensagem de marketing direto na sua conta do WhatsApp Business.
- **A campanha pausou sozinha.** Motivos mostrados na tela: WhatsApp desconectado, muitas falhas, limite do mês atingido ou termo não aceito.
- **Limite de mensagens?** Há uma cota mensal de mensagens de campanha por plano, com pacote avulso para comprar.
- **Posso usar uma imagem de outro site?** Não. O WhatsApp baixa a imagem, então só vale uma arte de Minha marca ou uma foto do Catálogo deste estabelecimento; endereço de outro site é recusado ao salvar.
- **E-mail?** Leva link de descadastro, e quem sai para de receber em todos os canais.
- **Apareceu uma campanha que eu não criei, com nome e data.** É uma rotina do CRM que rodou. Cada vez que uma rotina roda, ela vira uma campanha aqui, com o nome da rotina e a data. Se ela pausar, retome ou cancele aqui. Para mudar a rotina, vá em CRM, aba "Rotinas" ([crm.md](crm.md)).

## Pelo Claude
listar_campanhas (mostra o formulario quando a campanha envia um), criar_campanha (sempre como rascunho; aceita formulario, o id de um formulário ativo respondido pelo link, só no WhatsApp; imagem_url só aceita o link de uma arte de Minha marca, como os que listar_criacoes_marca traz, ou de uma foto do Catálogo, e endereço de outro site é recusado), agendar_campanha, pausar_campanha, retomar_campanha e cancelar_campanha. Termo de risco e compra de pacote: só pelo painel. No QR Code (Evolution), para mandar a muitos clientes, prefira uma campanha a vários enviar_mensagem seguidos: a campanha respeita o limite diário crescente da conexão.

## English
Campaigns sends messages to customers who agreed to receive news. You write the message, preview the audience, schedule it and follow results. The unofficial QR Code connection needs a risk term and has a daily limit, while the official API requires Meta template approval. On WhatsApp you can attach an active link form ("Formulário (opcional)"): each customer gets their own link at the end of the text, or in a "Responder formulário" button on the official connection. The campaign image must be a Brand Studio art (Minha marca) or a Catalog photo of this establishment; links to other sites are refused. Claude can list campaigns (showing the formulario when a campaign sends one), create (as draft, with an optional formulario), schedule, pause, resume and cancel them.
