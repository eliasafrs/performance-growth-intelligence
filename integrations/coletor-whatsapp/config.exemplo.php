<?php
// Copie para config.php na mesma pasta do wa.php e preencha. Não há segredo aqui.
return [
    // Número do WhatsApp da loja com DDI e DDD, só dígitos. Ex.: 5511999999999
    'whatsapp' => '55DDDNUMERO',
    // Começo da mensagem pronta. O coletor acrescenta " (cód. X-XXXX)".
    'mensagem' => 'Olá! Quero fazer um pedido',
    // Pasta onde os CSVs de cliques são gravados. Deve ficar FORA de public_html.
    // Deixe comentado para usar o padrão: um nível acima da pasta do site, em pgi-dados/.
    // 'pasta_dados' => '/home/USUARIO/pgi-dados',
];
