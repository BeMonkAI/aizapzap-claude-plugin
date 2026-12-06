# Cardápio / Serviços / Mídia kit / Catálogo
Link: https://aizapzap.com.br/dashboard/knowledge
Para quem: todos. O nome da aba muda: Cardápio (restaurante), Serviços (salão / estúdio / box e profissional autônomo), Mídia kit (creator) e Catálogo (marca local e demais).

## Para que serve
É o que a IA sabe para responder: pratos, serviços, produtos, formatos e perguntas frequentes. O que você cadastra aqui é o que a IA mostra, explica e cota para o cliente.

## Como usar
1. Clique em "Novo Item".
2. Preencha o nome (ou a pergunta, se for FAQ) e a descrição (ou a resposta).
3. Informe o preço em reais, se quiser que a IA venda o item, e uma foto opcional.
4. Em "Quem pode ver", escolha "Cliente pode ver" ou "Só para a IA (interno)".
5. Em "Avançado", escolha a categoria, uma data de validade e um arquivo, se precisar.
6. Salve. Use busca e filtro de categoria para achar itens, "Importar" (CSV ou JSON) e "Exportar" (CSV, JSON ou PDF).

## Dúvidas comuns
- **Item sem preço funciona?** A IA responde sobre ele, mas não aceita pedido desse item.
- **O que é "Só para a IA"?** A IA usa o texto como contexto, mas nunca mostra, cita nem vende o item ao cliente. Por padrão todo item é visível.
- **Categorias disponíveis?** Geral, Produtos e serviços, Instruções de Atendimento, Formas de Pagamento, Localização, Valores e FAQ.
- **Posso ter validade?** Sim. Em "Válido até" você define até quando o item vale.
- **Quais arquivos posso anexar?** PDF, Word, texto, PNG e JPG. A foto do item aceita PNG, JPG e WebP até 5 MB.
- **A IA manda a foto do prato?** No restaurante e na marca local, se algum item público e ativo do catálogo tem foto, a IA manda a foto como imagem quando o cliente pede para ver um prato. São até 3 fotos por resposta e cada foto conta 1 mensagem na franquia. No Instagram, no grupo do WhatsApp e no chat de teste a foto não é enviada: no grupo a IA pede para o cliente pedir no privado, e no chat de teste aparece "enviaria a foto do prato no WhatsApp". A foto aparece em Conversas como "[Foto] <nome do item>".
- **Como importar em massa?** Um CSV ou JSON com colunas como título, conteúdo, categoria e visibilidade. Linhas sem título são ignoradas.

## Pelo Claude
listar_catalogo e salvar_item_catalogo. listar_catalogo traz "tem_foto" de cada item. salvar_item_catalogo aceita image_url só se for uma foto já enviada pelo painel (Catálogo); com outro endereço responde "Use uma foto enviada pelo painel (Catálogo).", e null limpa a foto. Enviar a foto, importar, exportar e anexar arquivos: só pelo painel.

## English
This page is the AI's knowledge: menu items, services, products, media kit formats and FAQs. Items with a price can be sold by the AI, and items marked "AI only" are used as context but never shown to customers. In restaurants and local brands, when a public active item has a photo, the AI sends it as an image when the customer asks to see a dish (up to 3 photos per reply, each counting 1 message of the quota); it is not sent on Instagram, in WhatsApp groups (the AI asks the customer to ask in private) or in the test chat. Through Claude, listar_catalogo returns tem_foto and salvar_item_catalogo accepts image_url only for a photo already uploaded in the panel (null clears it); uploading is panel only.
