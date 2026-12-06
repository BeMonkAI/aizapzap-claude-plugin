# Pedidos
Link: https://aizapzap.com.br/dashboard/orders
Para quem: restaurante e marca local.

## Para que serve
Lista os pedidos que a IA fechou pelo WhatsApp. Você acompanha cada um e avança o status conforme o pedido anda. Não há criação manual de pedido.

## Como usar
1. Abra a página e veja os pedidos do mais novo para o mais antigo.
2. Em cada pedido há o cliente, os itens, o total e o tipo: "Na mesa" (com o nome e a área da mesa), "Entrega" (com o endereço) ou "Retirada". Pedido antigo sem tipo conta como entrega se tem endereço, senão como retirada.
3. Use o botão de avanço para mudar o status: Novo, Confirmado, Preparando, Pronto, Entregue.
4. Para cancelar, use "Cancelar" enquanto o pedido não estiver entregue.
5. Filtre por status no seletor do topo e por tipo: Todos, Mesa, Entrega ou Retirada.
6. A tela atualiza sozinha, ao vivo, e mostra um aviso na tela quando chega pedido novo.

## Dúvidas comuns
- **Um pedido entregue pode voltar?** Não. "Entregue" e "Cancelado" são finais.
- **Posso pular etapas?** O botão oferece só o próximo passo e o cancelamento.
- **Quantos pedidos aparecem?** Os 100 mais recentes.
- **A IA não está pegando pedidos.** Confira se há entrega ou retirada ligada no Perfil e se os itens têm preço no cardápio ou catálogo.
- **Como o cliente pede da mesa?** Pelo QR da mesa (veja [Mesas](mesas.md)). Restaurante com pelo menos uma mesa ativa aceita pedido na mesa, mesmo com entrega e retirada desligadas. Sem QR, a IA pergunta o nome da mesa e confere; mesa desconhecida dá uma resposta fixa, sem alerta ao dono. Pedido na mesa não tem endereço nem taxa de entrega.
- **Recebo aviso de pedido novo no WhatsApp?** Sim, se o interruptor do aviso no Perfil estiver ligado (padrão, para restaurante e marca local). O aviso vai para o contato de escalonamento configurado no WhatsApp e diz o tipo, por exemplo "Mesa 7 (Varanda)" ou "Entrega". Fora da janela de 24h da Meta vai por modelo de mensagem. Não consome a franquia e nunca atrapalha o pedido.
- **Entregar um pedido gera pontos?** Se a fidelidade estiver ativa, sim: o pedido entregue credita pontos ao cliente.
- **Por que vejo "Pedidos não disponíveis"?** O seu tipo de negócio vende horários, não pedidos.

## Pelo Claude
listar_pedidos, para consultar: traz "tipo", "mesa", "area" e "aviso_pedido_novo". configurar_aviso_pedido liga e desliga o aviso de pedido novo no WhatsApp. Mudar o status do pedido: só pelo painel.

## English
Orders lists what the AI closed on WhatsApp. You move each order forward (New, Confirmed, Preparing, Ready, Delivered) or cancel it before delivery. Orders cannot be created by hand. Restaurants and local brands only. The screen updates live and shows an on-screen notice for each new order, with a type filter (all, table, delivery, pickup); each order shows "Na mesa" with table and area, "Entrega" with the address or "Retirada". Restaurants with an active table take table orders (via the table QR or by the AI asking the table name), with no address or delivery fee. A new-order WhatsApp notice (on by default, switch in the Profile) goes to the escalation contact with the order type, by message template outside the 24h window, without using the quota. Claude: listar_pedidos returns tipo, mesa, area and aviso_pedido_novo, and configurar_aviso_pedido turns the notice on or off.
