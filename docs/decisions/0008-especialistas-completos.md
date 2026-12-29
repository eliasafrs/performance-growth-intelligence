# ADR 0008 — Quadro completo de especialistas

- **Status:** proposto (aceito quando o pull request for mesclado) · **Data:** 2026-12-29 · **Pedido por:** Eliasaf ("Crie as outras skills e agentes", 2026-12-29)
- **Continua:** [ADR 0001](0001-agentes-e-skills.md) e [ADR 0004](0004-definicoes-da-v1.md).

## Contexto
A especificação prevê 16 especialistas. Até a v0.5.0 havia 4 completos, 3 cobertos em parte e 9 ausentes. O ROADMAP previa criá-los por fases, depois de cada homologação. O responsável pediu todos agora.

## Decisão

| Especificação | Agente | Skill |
|---|---|---|
| growth-orchestrator | `growth-orchestrator` | `client-onboarding`, `growth-diagnosis` |
| meta-ads-specialist | `meta-ads-specialist` | `meta-ads` |
| google-ads-specialist | `google-ads-specialist` | `google-ads` |
| tracking-analytics-specialist | `tracking-specialist` | `tracking-implementation` |
| creative-strategist | `creative-specialist` | `creative-strategy` |
| copywriting-specialist | `copywriting-specialist` | `performance-copywriting` |
| cro-specialist | `cro-specialist` | `landing-page-optimization` |
| lead-management-specialist | `lead-management-specialist` | `lead-management` |
| followup-specialist | `followup-specialist` | `intelligent-followup` |
| sales-conversion-specialist | `sales-specialist` | `sales-conversion` |
| crm-automation-specialist | `crm-specialist` | `crm-management` |
| performance-analyst | `analytics-specialist` | `performance-analysis` |
| growth-strategist | `growth-specialist` | `growth-experiments` |
| competitor-intelligence | `competitor-specialist` | `competitor-research` |
| niche-hamburgueria | `hamburgueria-specialist` | `niche-hamburgueria` |
| niche-isp | `isp-specialist` | `niche-isp` |

Fora dos 16: `marketing-strategist`, `quality-auditor`, `financial-specialist` (o orquestrador e as Skills já o citavam) e a Skill `niche-builder` (item 6 da especificação).

1. **Nomes:** mantidos os que o repositório já citava, para não quebrar referências.
2. **Estrategista e crescimento separados:** `marketing-strategist` decide onde e com que oferta competir; `growth-specialist`, o que testar depois.
3. **Nicho com agente próprio** só quando há processo próprio (engenharia de cardápio; viabilidade e instalação). Os demais usam `niches/`.
4. **Não criadas:** `campaign-planning` e `campaign-audit`, porque repetiriam `marketing-strategy`, `meta-ads` e `google-ads`.
5. **Permissões:** nenhum especialista novo escreve, executa ou aciona outros. Leitura por conector só para quem analisa dados (rastreamento, performance, criativo e CRO). Hooks e `settings.json` não mudaram.

## Consequências
- O orquestrador precisa escolher menos: a tabela traz combinações de 2 a 4 por rodada.
- 13 especialistas entram **sem homologação com cliente**. A primeira entrega de cada um é tratada como teste.
- `niches/isp/` nasce de fontes públicas, sem piloto. O regime da Anatel por porte vem de fonte secundária e precisa do jurídico do provedor.
- As referências de plataforma têm data de 2026-12-29 e vencem em 6 meses.
