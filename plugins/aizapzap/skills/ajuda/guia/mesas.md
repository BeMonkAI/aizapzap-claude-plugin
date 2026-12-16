# Mesas (restaurante)
Link: https://aizapzap.com.br/dashboard/profile (cartão "Mesas" no Perfil do Estabelecimento). A mesa de cada reserva aparece em https://aizapzap.com.br/dashboard/reservations
Para quem: restaurante. O cartão "Mesas" aparece para todo restaurante, com ou sem "Aceitar reservas" ligado; reservas e mesa por reserva dependem de "Aceitar reservas".

## Para que serve
Cadastra as mesas do restaurante, com lugares e dias em que aceitam reserva, e o tempo que cada reserva ocupa a mesa. Com mesas cadastradas, a IA só confirma reserva quando há mesa do tamanho do grupo, e o sistema escolhe a mesa sozinho (ou junta até 3). Mesa que não aceita reserva fica para quem chega sem reservar.

Com áreas (varanda, salão interno, andares, subsolo), o cliente pode pedir onde quer sentar e, depois de reservar, recebe um link com a planta do horário para ver onde fica a mesa e trocar por outra livre.

## Como usar
1. No Perfil, vá até o cartão "Mesas" e clique em "Adicionar mesa".
2. Preencha "Nome da mesa" e "Lugares" (de 1 a 100).
3. Ligue ou desligue "Aceita reserva" e "Pode juntar" (se a mesa pode ser unida a outras para grupos maiores).
4. Em "Dias com reserva", marque os dias da semana em que a mesa aceita reserva (seg a dom).
5. Em "Tempo de mesa por reserva", deixe "Mesma regra todos os dias" e informe os minutos, ou ligue a chave para "Varia por dia" e informe os minutos de cada dia (de 30 a 480; o padrão é 120).
6. Clique em "Salvar mesas". Esse cartão tem botão próprio, separado do "Salvar Alterações" do Perfil. O salvamento é tudo ou nada: se der erro (por exemplo, nome repetido), nada é salvo e suas edições continuam na tela para corrigir.
7. Na tela Reservas, cada reserva mostra a mesa ("Mesa: ...") e a área, ou o selo "sem mesa". Para mudar, use "Trocar mesa", escolha de 1 a 3 mesas (agrupadas por área) e clique em "Salvar mesa". A troca aparece na hora na tela, sem recarregar. "Copiar link da mesa" copia o link da planta para mandar ao cliente.

### QR da mesa e pedido na mesa
1. No cartão "Mesas", cada mesa ativa tem um código QR de 6 caracteres. Use a folha de QR para imprimir (os botões somem na impressão) e cole o QR na mesa.
2. Para trocar o código de uma mesa, gere um código novo na folha de QR. O código antigo deixa de valer.
3. O QR abre o WhatsApp do estabelecimento com uma mensagem que traz o código da mesa. A conversa fica ligada à mesa por 4 horas (em grupo do WhatsApp não liga).
4. Restaurante com pelo menos uma mesa ativa aceita pedido na mesa, mesmo com entrega e retirada desligadas. Veja [Pedidos](pedidos.md).

### Áreas e planta (opcional)
1. No cartão "Mesas", em "Áreas", clique em "Adicionar área" e use uma das "Sugestões de área" (Varanda, Interno, 1º andar, 2º andar, Subsolo) ou digite o "Nome da área" (até 40 caracteres). Defina fileiras e colunas da planta (de 1 a 20).
2. Em cada mesa, escolha a "Área". Depois toque na mesa e num lugar vazio da planta para posicioná-la. Mesa com área mas sem lugar aparece em "Mesas fora da planta".
3. Clique em "Salvar mesas". Restaurante sem áreas continua funcionando como antes.

## Dúvidas comuns
- **Como o sistema escolhe a mesa?** Pega a menor mesa livre que caiba o grupo. Se nenhuma couber sozinha, junta 2 e depois 3 mesas marcadas como "Pode juntar", com a menor sobra de lugares.
- **A IA conta ao cliente qual é a mesa?** Não. A IA nunca cita nem escolhe mesa; com áreas, ela fala só da área. Ela também pergunta para quantas pessoas é a reserva antes de confirmar.
- **E se não houver mesa livre?** A IA não confirma aquele horário e oferece outro. No painel, "Nova reserva" avisa "Sem mesa livre para N pessoas nesse horário".
- **Qual tempo de mesa vale numa reserva?** O do dia em que a reserva começa. Mudar o tempo ou os dias de uma mesa não altera reservas já feitas.
- **O que acontece ao salvar?** Reservas futuras que ainda não tinham mesa recebem uma. Se alguma não couber, aparece o aviso "N reservas ficaram sem mesa": veja em Reservas e troque a mesa à mão.
- **Quando a mesa fica livre de novo?** Quando a reserva é cancelada, recusada ou marcada como não compareceu. A mesa de quem não compareceu volta a ficar livre e pode receber quem chega sem reservar.
- **E se a reserva ficar sem número de pessoas?** A IA sempre pergunta para quantas pessoas antes de confirmar. Se uma reserva futura ficar sem esse número, você recebe um aviso pelo WhatsApp, uma vez por reserva.
- **E se o cliente não usar o QR?** A IA pergunta o nome da mesa e confere. Se a mesa não existir, responde com uma frase fixa, sem alerta ao dono.
- **Pedido na mesa tem endereço ou taxa de entrega?** Não.
- **Posso excluir uma mesa?** Só se ela nunca teve reserva nem pedido na mesa. Se já teve, use "Desativar": ela sai das novas reservas e pode voltar com "Reativar".
- **Na troca, posso escolher mesa menor que o grupo?** Sim, a decisão é sua (o painel mostra um aviso). Mesa desativada, fora dos dias de reserva ou já ocupada no horário não pode. O cliente não é avisado da troca.
- **E se eu não cadastrar mesas?** As reservas seguem como antes, sem limite de lugares. Se as mesas existem mas nenhuma aceita reserva num dia, esse dia fica sem horário de reserva.
- **Posso ter duas mesas com o mesmo nome?** Não entre as ativas.
- **Ao reativar uma mesa apareceu "Outra mesa ativa já usa o código do QR desta mesa".** Enquanto ela estava desativada, outra mesa ficou com o mesmo código. Gere um código novo para a outra mesa na folha de QR e salve de novo.
- **Como o cliente escolhe a área?** Ele diz na conversa ("quero na varanda") e a IA só reserva mesa dessa área. Se não houver lugar, a IA responde "Na área Varanda não tem mesa para N pessoas nesse horário. Tem lugar em: ..." e pergunta se ele quer outra área. A IA cita a área, nunca o nome da mesa.
- **A IA junta mesas de áreas diferentes?** Não. Com áreas, só junta mesas da mesma área.
- **O que o link da planta mostra?** Depois da reserva, o cliente recebe "Sua mesa fica na área X. Veja a planta ou troque: <link>". No link ele vê as áreas, a mesa dele destacada e quais mesas estão livres naquele horário, sem dados de outros clientes.
- **O cliente pode trocar de mesa pelo link?** Sim, até 1 hora antes da reserva, para uma mesa livre que caiba o grupo (com no máximo 2 lugares a mais). Reserva com mais de uma mesa só vê a planta. Você não recebe aviso; a troca aparece em Reservas.
- **Posso desativar uma área?** Só depois de tirar ou desativar as mesas dela.
- **E se eu diminuir a planta?** Não dá para deixar mesa fora dela: mova as mesas antes ou o salvamento é recusado.

## Pelo Claude
listar_mesas mostra as mesas (lugares, se aceita reserva, dias de reserva, se pode juntar, se está ativa) e o tempo de mesa. salvar_mesas cria ou edita mesas e o tempo de mesa (tempo_mesa_minutos para todos os dias, tempo_mesa_por_dia para dias específicos, como { sab: 180 }; null volta para a mesma regra) e conta as reservas que ficaram sem mesa. Como no painel, é tudo ou nada: se der erro, nada é salvo. Para tirar uma mesa de uso, ativa false. listar_reservas mostra as mesas de cada reserva e trocar_mesa_reserva troca a mesa de uma reserva (1 a 3 mesas, no mesmo horário). QR pelo Claude: listar_mesas traz "codigo_qr" e "link_qr" de cada mesa, e salvar_mesas aceita "novo_codigo" para gerar um código novo. Excluir mesa: só pelo painel.

Áreas pelo Claude: listar_mesas também traz as áreas (nome, fileiras e colunas) e a área e posição de cada mesa; salvar_mesas aceita "areas" (criar, renomear, mudar a planta, desativar) e, por mesa, "area" e "posicao" (linha e coluna). criar_reserva aceita "area" (mesmas respostas da IA quando a área não tem lugar), remarcar_reserva tenta manter a área e listar_reservas traz a área e o link da planta ("link_mesa"). Exemplo: "Crie as áreas Varanda e Interno e coloque as mesas 1 a 4 na varanda".

## English
Tables (restaurants) live in the "Mesas" card of the Business Profile. Register each table with seats, whether it takes reservations, booking days and whether it can be joined, plus the table time per reservation (same every day or per day, 30 to 480 minutes, default 120). The AI only confirms a booking when a table fits the party, and the system picks the smallest fit or joins up to 3 tables; the AI never names the table. Saving is all or nothing. A table is freed when the reservation is cancelled, rejected or marked as no show, so it can take walk-ins. Reservations shows each booking's table or a "sem mesa" badge, and "Trocar mesa" swaps it, showing up right away. Claude can use listar_mesas, salvar_mesas and trocar_mesa_reserva; deleting a table is panel only. Optional areas (veranda, indoor, floors, basement): add them in "Áreas", set a grid of 1 to 20 rows and columns and place each table on it. Customers can ask for an area in the chat (the AI only books there, never joins tables across areas and says which areas have room), and after booking they get a floor plan link showing their table and the free ones for that time, where they can switch to another free table that fits the party (up to 2 extra seats) until 1 hour before, with no notice to the owner. Through Claude, listar_mesas and salvar_mesas handle areas and positions, criar_reserva takes "area" and listar_reservas returns the area and the floor plan link. Table QR: every active table has a 6 character QR code; print the QR sheet (buttons hide when printing) or generate a new code (the old one stops working). The QR opens the establishment's WhatsApp with a message carrying the table code and the chat stays tied to the table for 4 hours (not in WhatsApp groups). A restaurant with at least one active table takes table orders even with delivery and pickup off, with no address or delivery fee; without a QR the AI asks for the table name. A table that already had a table order cannot be deleted: deactivate it. Claude: listar_mesas returns codigo_qr and link_qr, salvar_mesas takes novo_codigo.
