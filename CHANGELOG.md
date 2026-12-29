# Changelog

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [versionamento semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

## [0.7.0] — 2026-12-29

### Adicionado
- Skill `motion-video`: roteiro cena a cena, legenda, narração e vídeo curto para Reels, Stories e feed, usada pelo `creative-specialist`.
- `scripts/gerar_video.py`: monta o MP4 e o `.srt` na própria máquina (Python, Pillow e ffmpeg), sem rede. Recusa número sem origem, campo pendente, imagem sem classificação e trilha sem licença.
- Testes da Skill (`tests/test_motion_video.py`).

### Alterado
- `growth-orchestrator` e `creative-strategy` encaminham pedidos de vídeo pronto para `motion-video`.

## [0.6.0] — 2026-12-29

### Adicionado
- 13 agentes: `tracking-specialist`, `creative-specialist`, `copywriting-specialist`, `cro-specialist`, `competitor-specialist`, `lead-management-specialist`, `sales-specialist`, `crm-specialist`, `analytics-specialist`, `financial-specialist`, `growth-specialist`, `hamburgueria-specialist`, `isp-specialist`. Todos sem escrita, com entrega ao orquestrador.
- 13 Skills: `creative-strategy`, `performance-copywriting`, `landing-page-optimization`, `competitor-research`, `lead-management`, `sales-conversion`, `crm-management`, `performance-analysis`, `financial-analysis`, `growth-experiments`, `niche-hamburgueria`, `niche-isp`, `niche-builder`.
- Nicho `niches/isp/` (provedor FTTH) com estratégia geográfica, 12 situações de follow-up e regras da Anatel com fonte. Ainda não validado por operador do setor.
- ADR 0008 com a lista final, as fronteiras e o que ficou de fora.
- Testes dos especialistas (`tests/test_specialists.py`).

### Alterado
- `growth-orchestrator`: roteamento completo, combinações por situação e fronteiras entre especialistas. Deixa de carregar `tracking-implementation`, que passa ao `tracking-specialist`.
- `quality-auditor`: verificações por tipo de entrega.
- Referências a especialistas "Fase 2" e "Fase 3" trocadas pelos agentes e Skills que agora existem.

## [0.5.0] — 2026-12-18

### Adicionado
- ADR 0007: etapa 2 do CRM com Chatwoot autohospedado (Oracle Cloud grátis) e WhatsApp oficial em coexistência.
- `infra/chatwoot/`: Docker Compose com versão fixa, Caddy (HTTPS), `instalar.sh` e `backup.sh`.
- Comando `chatwoot-pedidos` (somente leitura): conversas com etiqueta `pago` viram `pedidos-chatwoot.csv`, com código de origem e `ctwa_clid`.
- `integrations/coletor-whatsapp/pgi-wa.js`: desvia os links de WhatsApp do site para o coletor sem alterar o código do Lovable.
- Guia `docs/integrations/guia-chatwoot-oracle.md`.

### Alterado
- `meta-conversoes` usa `action_source` `business_messaging` com `ctwa_clid` e WABA quando o pedido veio de anúncio Click-to-WhatsApp.
- Comandos de pedidos leem a planilha e o arquivo do Chatwoot juntos.

## [0.4.0] — 2026-12-17

### Adicionado
- ADR 0006 (aceito em 2026-12-18 para a etapa 1): CRM leve com WhatsApp e rastreio de vendas por origem, sem CRM contratado na etapa 1.
- `integrations/coletor-whatsapp/wa.php`: coletor de cliques para o cPanel; gera código de origem, grava gclid/fbc/UTMs fora da pasta pública e abre o WhatsApp com mensagem pronta.
- Comandos `vendas-por-origem` (pedido x clique, `RASTREADO`/`DECLARADO`) e `google-conversoes` (arquivo de conversões offline do Google Ads, sem envio).
- Guia `docs/integrations/guia-crm-whatsapp.md`.
- Testes `tests/test_crm_whatsapp.py`, incluindo o coletor PHP em servidor local.

### Alterado
- `pedidos-confirmados.csv` aceita a coluna opcional `codigo_origem`, datas DD/MM/AAAA e horas HH:MM:SS (exportação do Google Planilhas); planilhas antigas continuam válidas.
- `meta-conversoes` acrescenta `fbc`/`fbp` ao Purchase quando o pedido casa com um clique.

## [0.3.0] — 2026-12-17

### Adicionado
- ADR 0005: integração com Meta e Google em modo leitura pelos conectores MCP oficiais; substitui o item "sem APIs" do ADR 0004.
- `.mcp.json` com os conectores `meta_ads` (Meta Ads MCP), `google_ads` (Google Ads MCP, namespaces de alteração desligados em `integrations/google-ads/tools_config.yaml`) e `google_analytics` (GA4 MCP).
- `.claude/hooks/integrations-policy.json`: padrões de ferramentas de leitura por conector; o resto é tratado como execução (fail-closed).
- `integrations/pgi_integrations.py`: valida a planilha de pedidos confirmados, gera resumo sem dados pessoais e prepara eventos da Conversions API do Meta (simulação; envio só com `--send`).
- Modelo `templates/pedidos-confirmados.csv` e `.env.example` com credenciais por cliente.
- Skill `tracking-implementation` (mensuração de ponta a ponta até o pedido confirmado).
- Guias `docs/integrations/guia-conexao.md` e `docs/integrations/guia-medicao-site.md`.
- Testes das integrações (`tests/test_integrations.py`).

### Alterado
- Hooks `pre-execution-check` e `approval-validator` passam a usar a política de integrações; scripts de `integrations/` só contam como execução com `--send` ou outra flag de execução.
- `.claude/settings.json`: conectores habilitados, ferramentas de escrita conhecidas negadas por nome, `.mcp.json` e `tools_config.yaml` protegidos.
- `growth-orchestrator`, `meta-ads-specialist` e `google-ads-specialist` recebem as ferramentas de leitura dos conectores.
- Rules `security.md`, `approval-policy.md` e `client-isolation.md` atualizadas para o ADR 0005.

### Adicionado
- Rodada 0 da homologação do piloto Entre Irmãos (`clients/entre-irmaos/history/2026-12-12-homologacao/`).
- Rodada 1 da homologação, com as respostas do dono registradas como `DECLARADO` no perfil (`clients/entre-irmaos/history/2026-12-12-homologacao-rodada1/`).

### Corrigido
- Pedido de avaliação feito a todos os clientes atendidos, sem filtrar por satisfação (`niches/hamburgueria/followup.md`, Skill `intelligent-followup`).

## [0.2.0] — 2026-12-12

### Adicionado
- Agentes do piloto A: `marketing-strategist`, `meta-ads-specialist`, `google-ads-specialist`, `followup-specialist` (somente leitura; entregas voltam ao orquestrador).
- Skills `marketing-strategy`, `meta-ads`, `google-ads`, `intelligent-followup`, com referências oficiais datadas.
- Nicho `niches/hamburgueria/` (modelo de negócio, público, oferta, aquisição, funil, follow-up, indicadores; sem benchmarks sem fonte).
- Cliente `clients/entre-irmaos/` em onboarding, a partir de fontes públicas, com 12 perguntas da primeira rodada.
- Questionário `templates/client-onboarding.md`; `OPEN-QUESTIONS.md` e `SOURCES.md` no template de cliente.
- Fluxo de homologação `workflows/entre-irmaos/` (etapas, portões, 5 pedidos prontos, critérios de aceite, como executar).
- Testes do piloto (`tests/test_pilot.py`).

### Alterado
- `growth-orchestrator`: tabela de roteamento com os agentes do piloto e uso de fluxos prontos.

## [0.1.0] — 2026-12-12

### Adicionado
- Fundação do projeto (Fase 1): `CLAUDE.md`, `README.md`, `ROADMAP.md`, `VERSION`.
- `.claude/settings.json` com o `growth-orchestrator` como agente principal, permissões restritivas e hooks.
- Rules de governança: segurança, política de aprovação, integridade de dados, isolamento de clientes, padrões de marketing.
- Hooks `pre-execution-check`, `approval-validator` e `audit-logger` (Python 3, sem dependências).
- Agentes `growth-orchestrator` e `quality-auditor`.
- Skills `client-onboarding` e `growth-diagnosis`.
- Templates de Skill, agente, nicho, cliente, campanha, briefing criativo, relatórios semanal e mensal, follow-up, plano estratégico e auditoria.
- Protocolo de entrega entre agentes, visão de arquitetura e ADRs 0001 a 0003.
- Testes da Fase 1 (`tests/run-phase1.sh`).
- ADR 0004 com as definições da v1 e o protocolo de comunicação entre especialistas.
- Template `specialist-delivery.md`; entrega com contexto, diagnóstico, dados utilizados, recomendações, justificativas, hipóteses, riscos, indicadores e próxima ação.

### Alterado
- Orquestrador renomeado para `growth-orchestrator`.
- Template de Skill movido para `templates/skill-template.md`.
