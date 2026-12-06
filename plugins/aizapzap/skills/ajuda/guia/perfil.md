# Perfil do Estabelecimento
Link: https://aizapzap.com.br/dashboard/profile
Para quem: todos. Algumas seções dependem do tipo: pedidos e entrega (restaurante e marca local), reservas de mesa (restaurante), políticas, privacidade da agenda Google e confirmação automática (negócios com agenda).

## Para que serve
Reúne os dados do negócio que a IA usa para atender: nome, telefone, bio, endereço, horários e regras. Também é onde se troca o tipo de negócio e se definem os avisos que você recebe.

## Como usar
1. Em "Tipo de Negócio", escolha o tipo certo (restaurante, salão / estúdio wellness / box de CrossFit, marca local, profissional autônomo, creator ou agência de marketing, esta só no plano pago ou no teste).
2. Preencha nome, telefone e bio em "Informações Básicas".
3. Informe endereço e, se entrega, a região atendida.
4. Para restaurante e marca: ligue "Fazemos entrega" (com taxa) e/ou "Cliente pode retirar no local".
5. Marque os horários de funcionamento por dia.
6. Em "Mais opções", ajuste o horário da IA, as políticas de cancelamento e faltas, e as notificações.
7. Clique em "Salvar Alterações".
8. No fim da página, o cartão "Dados de recebimento" (titular, CPF/CNPJ, chaves Pix e nomes na fatura do cartão) tem o próprio botão "Salvar". Esses dados vão nas cobranças aos clientes e nas aulas pagas e servem para conferir os comprovantes. Só o administrador do estabelecimento altera esse cartão: para os outros membros os campos aparecem bloqueados, com o aviso "Só o administrador do estabelecimento altera os dados de recebimento." Veja [Cobranças](cobrancas.md).

## Dúvidas comuns
- **O que muda ao trocar o tipo de negócio?** As páginas do painel e o atendimento da IA mudam na hora. Pedidos em aberto, fila de espera e reservas futuras que o novo tipo não usa são cancelados, sem aviso aos clientes. Há uma tela de confirmação antes.
- **E se eu desligar entrega e retirada?** A IA deixa de receber pedidos pelo WhatsApp.
- **Para que serve a região de entrega?** A IA usa o texto para confirmar se o cliente está na área atendida.
- **Como a IA decide quando responder?** Em "Horário de Atendimento da IA": sempre ativa, só fora do horário comercial, ou horário personalizado.
- **Como ligar reservas no restaurante?** Ative "Aceitar reservas". Desligado, a aba Reservas some do menu e a IA foca em fila e cardápio.
- **Onde cadastro as mesas do restaurante?** No cartão "Mesas", que aparece para todo restaurante, com ou sem "Aceitar reservas", e tem o próprio botão "Salvar mesas". Veja [Mesas](mesas.md).
- **Como ligo ou desligo o aviso de pedido novo no WhatsApp?** Restaurante e marca local têm um interruptor para o aviso de pedido novo no Perfil, ligado por padrão. O aviso vai para o contato de escalonamento configurado no WhatsApp. Veja [Pedidos](pedidos.md).
- **Telefones e e-mails de administradores?** Em "Notificações" você cadastra quem recebe os avisos. O telefone vai no formato +5511999999999.

## Pelo Claude
ver_perfil, atualizar_perfil e atualizar_horario. Mesas: listar_mesas e salvar_mesas (veja [Mesas](mesas.md)). Aviso de pedido novo: configurar_aviso_pedido (veja [Pedidos](pedidos.md)). Trocar o tipo de negócio e mudar os dados de recebimento: só pelo painel.

## English
Business Profile holds the data the AI relies on: name, phone, bio, address, hours, delivery and pickup, policies and notifications. Changing the business type happens here and cancels open items the new type does not use. The "Dados de recebimento" card at the bottom (account holder, CPF/CNPJ, Pix keys, card statement names) has its own Save button and feeds customer charges and paid classes, for every business type. Only the establishment admin can change it (other members see the fields locked), and Claude cannot change it. Restaurants and local brands also have a switch for the new-order WhatsApp notice (on by default; Claude: configurar_aviso_pedido), and the "Mesas" card now shows for every restaurant.
