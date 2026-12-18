<?php
/**
 * PGI - coletor de cliques para o WhatsApp (CRM leve, etapa 1).
 *
 * Fica no cPanel do site do cliente, ao lado do index.html. Todo link de WhatsApp
 * (botão do site, bio do Instagram, Perfil da Empresa no Google, anúncios) aponta para
 *   https://SITE/wa.php?o=ORIGEM&utm_source=...&utm_campaign=...
 * O coletor:
 *   1. gera um código curto (ex.: G-7K2M) com a letra da origem;
 *   2. grava UMA linha em CSV FORA da pasta pública: código, horário, origem, gclid/gbraid/wbraid,
 *      fbclid/fbc/fbp e UTMs. Nada de nome, telefone, IP ou texto de conversa;
 *   3. redireciona para o WhatsApp da loja com a mensagem pronta (ou o texto do carrinho, parâmetro
 *      msg, que não é gravado) terminando no código.
 * A loja anota o código no registro de pedidos e o PGI cruza pedido x clique.
 *
 * Configuração: copie config.exemplo.php para config.php (mesma pasta) e preencha.
 * PHP 7.4 ou superior. Sem banco de dados, sem bibliotecas.
 */
declare(strict_types=1);

$config = __DIR__ . '/config.php';
if (!is_file($config)) {
    http_response_code(500);
    exit('Coletor sem config.php.');
}
$cfg = require $config;

const ORIGENS = [
    // parametro o => letra do código
    'site'   => 'S', // botão do site, sem anúncio identificado
    'ig'     => 'I', // link da bio do Instagram
    'fb'     => 'F', // página do Facebook
    'gmb'    => 'N', // Perfil da Empresa no Google (Maps)
    'meta'   => 'M', // anúncio Meta (Instagram/Facebook)
    'google' => 'G', // anúncio Google Ads
    'outro'  => 'O',
];
const ALFABETO = '23456789ABCDEFGHJKMNPQRSTUVWXYZ'; // sem 0/O, 1/I/L

function param(string $nome, int $max = 200): string
{
    $v = isset($_GET[$nome]) && is_string($_GET[$nome]) ? trim($_GET[$nome]) : '';
    // Só caracteres seguros para CSV e URL; corta tamanho.
    $v = preg_replace('/[^A-Za-z0-9_\-\.\~]/', '', $v) ?? '';
    return substr($v, 0, $max);
}

function cookie(string $nome): string
{
    $v = isset($_COOKIE[$nome]) && is_string($_COOKIE[$nome]) ? $_COOKIE[$nome] : '';
    $v = preg_replace('/[^A-Za-z0-9_\-\.]/', '', $v) ?? '';
    return substr($v, 0, 200);
}

function origem_da_visita(): string
{
    $o = strtolower(param('o', 20));
    if (param('gclid') !== '' || param('gbraid') !== '' || param('wbraid') !== '') {
        return 'google';
    }
    $src = strtolower(param('utm_source', 40));
    $med = strtolower(param('utm_medium', 40));
    $pago = in_array($med, ['cpc', 'paid', 'pago', 'paid_social', 'ads'], true);
    if (param('fbclid') !== '' && $pago) {
        return 'meta';
    }
    if ($pago && in_array($src, ['facebook', 'instagram', 'meta', 'fb', 'ig'], true)) {
        return 'meta';
    }
    if ($pago && $src === 'google') {
        return 'google';
    }
    return array_key_exists($o, ORIGENS) ? $o : 'site';
}

function gerar_codigo(string $letra): string
{
    $c = '';
    for ($i = 0; $i < 4; $i++) {
        $c .= ALFABETO[random_int(0, strlen(ALFABETO) - 1)];
    }
    return $letra . '-' . $c;
}

$origem = origem_da_visita();
$codigo = gerar_codigo(ORIGENS[$origem]);
$agora = new DateTimeImmutable('now', new DateTimeZone('America/Sao_Paulo'));
$fbclid = param('fbclid', 500);
$fbc = cookie('_fbc');
if ($fbc === '' && $fbclid !== '') {
    // Formato da Meta: fb.1.{milissegundos}.{fbclid}
    $fbc = 'fb.1.' . ((int) round(microtime(true) * 1000)) . '.' . $fbclid;
}

$linha = [
    'codigo'       => $codigo,
    'data_hora'    => $agora->format('Y-m-d H:i:s'),
    'origem'       => $origem,
    'gclid'        => param('gclid', 500),
    'gbraid'       => param('gbraid', 500),
    'wbraid'       => param('wbraid', 500),
    'fbc'          => $fbc,
    'fbp'          => cookie('_fbp'),
    'utm_source'   => param('utm_source', 80),
    'utm_medium'   => param('utm_medium', 80),
    'utm_campaign' => param('utm_campaign', 120),
    'utm_content'  => param('utm_content', 120),
    'utm_term'     => param('utm_term', 120),
];

// Pasta de dados fora da pública. Padrão: /home/USUARIO/pgi-dados (um nível acima de public_html).
$pasta = $cfg['pasta_dados'] ?? dirname(__DIR__) . '/pgi-dados';
if (!is_dir($pasta)) {
    @mkdir($pasta, 0700, true);
}
$arquivo = $pasta . '/cliques-' . $agora->format('Y-m') . '.csv';
$novo = !is_file($arquivo);
$fh = @fopen($arquivo, 'ab');
if ($fh !== false) {
    if (flock($fh, LOCK_EX)) {
        if ($novo) {
            fputcsv($fh, array_keys($linha), ';');
        }
        fputcsv($fh, array_values($linha), ';');
        fflush($fh);
        flock($fh, LOCK_UN);
    }
    fclose($fh);
}
// Mesmo se a gravação falhar, o cliente segue para o WhatsApp: nunca perder o pedido por causa da medição.

$numero = preg_replace('/\D/', '', (string) ($cfg['whatsapp'] ?? '')) ?? '';
// "msg": texto do carrinho montado pelo site (itens e total). Só repassado ao WhatsApp, nunca gravado.
$msg = isset($_GET['msg']) && is_string($_GET['msg']) ? trim($_GET['msg']) : '';
$msg = preg_replace('/[\x00-\x09\x0B-\x1F\x7F]/u', '', $msg) ?? '';
$msg = function_exists('mb_substr') ? mb_substr($msg, 0, 1500) : substr($msg, 0, 1500);
$base = $msg !== '' ? $msg : (string) ($cfg['mensagem'] ?? 'Olá! Quero fazer um pedido');
$texto = $base . "\n(cód. " . $codigo . ')';
$destino = 'https://wa.me/' . $numero . '?text=' . rawurlencode($texto);

header('Cache-Control: no-store');
header('Referrer-Policy: no-referrer');
header('Location: ' . $destino, true, 302);
exit;
