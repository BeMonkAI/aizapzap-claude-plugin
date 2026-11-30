# Aulas
Link: https://aizapzap.com.br/dashboard/classes
Para quem: só o tipo de negócio "Salão / Estúdio Wellness / Box de CrossFit".

## Para que serve
Monta a grade de aulas em grupo (por exemplo Hot Yoga, Pilates ou o WOD do box) com número de vagas. A IA inscreve os alunos pelo WhatsApp até lotar; com a aula cheia, o aluno entra na fila de espera por ordem de chegada e sabe a posição dele. Quando alguém desiste, a vaga é oferecida ao primeiro da fila, que precisa confirmar dentro do prazo que você define.

## Como usar
1. Clique em "Nova aula" e preencha nome, "Tipo (opcional)" (ex.: Spinning, Pilates), "Descrição / treino", vagas, dias da semana, horário, duração e "Instrutor (opcional)". As aulas das próximas 4 semanas aparecem na hora. O tipo aparece na lista e serve de filtro ("Tipo") no alto da semana.
2. Para o aluno escolher onde fica (a bike, o tapete), ligue "Lugar marcado". Em "Usar layout" escolha um formato pronto em "Padrões" ("2 fileiras de 10", "4 fileiras de 5", "5 fileiras de 4" ou "3 fileiras de 7", todos com o instrutor na frente) ou um dos seus em "Meus layouts". Ou monte à mão: "Fileiras" e "Colunas", depois "Lugares" (toque numa célula para pôr ou tirar um lugar), "Instrutor" (toque onde fica o instrutor), "Renomear" e "Numerar". As vagas passam a ser o número de lugares.
3. Montou a sala? Use "Salvar como layout" e dê um nome (ex.: "Sala 1") para usar de novo em outras aulas. Em "Gerenciar layouts" você renomeia ou apaga. Usar um layout copia o mapa para a aula: mudar ou apagar o layout depois não mexe nas aulas nem tira ninguém do lugar.
4. Navegue pela semana com "Semana anterior", "Hoje" e "Próxima semana". Cada aula mostra as vagas ocupadas (ex.: "12/15 vagas") ou "Lotada · fila 3".
5. Clique numa aula para ver "Inscritos" (com o lugar de cada um), "Fila de espera" numerada, a "Vaga oferecida" com o horário limite ("confirmar até") e o "Mapa de lugares".
6. Para inscrever alguém que chegou por fora do WhatsApp, use "Inscrever aluno" e busque o cliente pelo nome ou telefone (só aluno cadastrado e ativo). Para tirar alguém, use "Remover". Em aula com lugar marcado, "Trocar lugar" muda o aluno de lugar e "Copiar link do lugar" copia o link para mandar a ele.
7. Para mudar só uma aula (o treino do dia ou as vagas daquela data), use "Editar só esta aula". Para mudar todas, edite a aula em "Grades". O mapa de lugares só muda pela grade.
8. "Cancelar aula" cancela só aquela data e avisa os inscritos e a fila pelo WhatsApp.
9. Em "Prazo para confirmar a vaga (minutos)", defina quanto tempo o primeiro da fila tem para aceitar (de 5 a 1440; padrão 30).

## Dúvidas comuns
- **Como a fila anda?** Por ordem de chegada. Se o primeiro não confirmar no prazo, a vaga vai para o próximo. O prazo nunca passa do horário da aula, e depois que a aula começa a fila é encerrada.
- **O aluno precisa confirmar?** Sim. Ele recebe a oferta no WhatsApp e confirma respondendo; a IA cuida disso.
- **O que é "aviso não enviado"?** A oferta não chegou ao aluno, normalmente porque ele não falou com você nas últimas 24 horas no WhatsApp oficial. Você recebe um alerta; fale com o aluno para ele não perder a vaga.
- **E se eu mudar o horário na grade?** Os inscritos e a fila vão junto para o novo horário e são avisados pelo WhatsApp.
- **Posso reduzir as vagas?** Só até o número de pessoas já inscritas naquela aula; antes, remova alguém.
- **Uma pessoa pode pegar duas vagas na mesma aula?** Não, é uma vaga por número de WhatsApp.
- **Como paro uma aula que não vai mais acontecer?** Em "Grades", use "Desativar aula": as próximas datas sem inscritos saem da agenda; as que já têm alunos continuam. Dá para reativar depois.
- **A aula ocupa a agenda do instrutor?** Sim. No horário da aula, a IA não marca atendimento individual com ele.
- **Onde ficam o titular e as chaves Pix das aulas pagas?** No Perfil do Estabelecimento, cartão "Dados de recebimento", junto das cobranças aos clientes. Na tela Aulas ficou só o atalho "Abrir o Perfil".
- **Aula já começou, por que não consigo editar?** Aula que já começou fica fechada para edição, cancelamento, inscrições e troca de lugar.
- **Como o aluno escolhe o lugar?** Ao se inscrever pelo WhatsApp, a resposta traz "Seu lugar: N" e um link. No link ele vê o mapa da aula, com o instrutor, e troca para um lugar livre em "Confirmar lugar". Em aula paga, o link chega depois do comprovante confirmado.
- **Quem chega sem escolher fica onde?** No primeiro lugar livre, na ordem do mapa.
- **E se eu mudar o mapa com gente inscrita?** Quem estava num lugar que deixou de existir vai para o primeiro lugar livre; o painel avisa quantos alunos mudam de lugar antes de salvar.
- **Quantos layouts posso salvar?** Até 50, com nomes diferentes. Os nomes dos formatos prontos (como "2x10") são reservados.

## Pelo Claude
O Claude consulta as aulas com listar_aulas. Peça, por exemplo: "Quais aulas tenho esta semana?", "Quantas vagas livres tem a aula de amanhã?", "Quem está na fila do Hot Yoga de sexta?" ou "Quais bikes estão livres no spinning de terça?".
- Funciona por período (dia de início e de fim), até 200 aulas por vez.
- Mostra as grades (nome, tipo, dias, horário, duração, vagas, instrutor, lugar marcado e se está ativa) e, por aula, inscritos com o lugar de cada um, lugares livres, fila de espera em ordem e vagas oferecidas com o prazo.

Ele também faz pelo Claude, com as mesmas regras do painel:
- Criar e editar grade (criar_aula, editar_aula), com tipo, mapa de lugares (fileiras, colunas, lugares e onde fica o instrutor) ou um layout pronto ou salvo, e desativar ou reativar.
- Editar só uma aula (editar_sessao_aula), inscrever e remover aluno (inscrever_aluno_aula, remover_aluno_aula), trocar o aluno de lugar (trocar_lugar_aula) e mudar o prazo para confirmar a vaga (configurar_prazo_vaga_aula).
- Layouts: listar os prontos e os seus (listar_layouts_aula), salvar ou renomear (salvar_layout_aula) e apagar um layout salvo (apagar_layout_aula; as aulas que usaram continuam iguais).
- Exemplo: "Crie a aula Spinning às terças 7h com o layout 2x10" ou "Salve este mapa como Sala 2".
- Só existe no tipo de negócio "Salão / Estúdio Wellness / Box de CrossFit". Nos outros tipos o Claude avisa que não se aplica.

Fica só no painel: cancelar aula, marcar pago, estender o prazo de pagamento, ver comprovantes e mudar os dados de recebimento (titular e chave Pix).

## English
Classes lets a salon, wellness studio or CrossFit box run recurring group classes with a set number of spots. The AI enrolls students on WhatsApp until the class is full, then adds them to a first come, first served waitlist and tells them their position. When someone drops out, the first in line gets the spot and must confirm within the deadline you set (5 to 1440 minutes, default 30). "Notice not sent" means the offer did not reach the student, usually because of WhatsApp's 24 hour window; you get an alert. Classes can have a type (e.g. Spinning, Pilates) and assigned seats: turn on "Assigned seats" and pick a preset ("2 rows of 10", "4 rows of 5", "5 rows of 4", "3 rows of 7", all with the instructor up front), one of your saved layouts, or draw rows, columns, seats and the instructor yourself; "Save as layout" keeps it for other classes (up to 50; applying a layout copies the map, so editing or deleting it later never moves anyone). Students get "Your seat: N" and a link to pick another free seat; in paid classes the link comes after the receipt is confirmed. Only for the "Salon / Wellness Studio / CrossFit Box" business type. Through Claude you can list classes (listar_aulas, with seats), create and edit series with a seat map or layout, edit one class, enroll and remove students, swap seats, set the offer deadline and list, save, rename or delete layouts. Cancelling a class, marking it paid, extending the payment deadline, receipts and payment receiver data stay in the panel.
