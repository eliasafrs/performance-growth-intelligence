---
tipo: AUDITORIA
documento: 99-plano-consolidado.md (+ 00, 01, 02, 03, PED/ENT -11 a -15)
auditor: quality-auditor
data: 2026-12-12
veredito: aprovado_com_ajustes
ajustes_obrigatorios: 8
ajustes_aplicados: 8
reauditoria: não (o auditor declarou que, com os ajustes feitos, o plano pode sair sem nova auditoria)
---

# Auditoria E7: rodada 1, registro do orquestrador

Veredito: **aprovado com ajustes**, sem falha bloqueante. Abaixo, o que o auditor exigiu e o que foi feito.

## Ajustes obrigatórios aplicados
| # | Pedido do auditor | Aplicado em | O que mudou |
|---|---|---|---|
| 1 | Margem do Mais Que Abundante "≤ 32,90" → "≈ 32,90", explicando que é o teto otimista | `99-plano-consolidado.md`, Oportunidade | "≈ R$ 32,90" e a nota "teto otimista (L_sup), válido só se R$ 20 for o CMV do Mais Que Abundante (`HIPÓTESE`)" |
| 2 | Rótulos de origem da tabela de margem | Idem | Acrescentada a `HIPÓTESE` "o maior lanche é o Mais Que Abundante", ao lado de CMV ≤ 20 e preço igual no iFood (S2, S10) |
| 3 | Conta do "+120" | Plano, Resumo item 4; ENT-12, Resumo | Plano: "`ESTIMADO`: 5 × 30 − 30, com '30 por mês' `HIPÓTESE`". ENT-12: "(5 × 30 − 30 = 4 × 30)" |
| 4 | Números sem rótulo no plano | Plano: Situação, Riscos, Conflitos | 450 + 150 "`DECLARADO` cada valor, soma `ESTIMADO`"; raio de 1 km `PÚBLICO` (Marketing API Basic Targeting, 2026-12-12; ENT-13), em dois lugares; prazos de leitura "`HIPÓTESE`, D-G4" |
| 5 | Competitor-research entre os especialistas sem agente | Plano, seção final | Linha da Fase 5: etapa 2 não executada, nenhuma afirmação sobre concorrentes |
| 6 | AP-G15 ligada à D1, não à D7; aprovação da mudança no site | Plano, Aprovações | Item dividido em três: D1/AP-G15 (registro), D7/AP-G3 (UTM do Perfil) e mudança no site para levar `utm_content` ao WhatsApp |
| 7 | Exemplos com entrada arbitrária | ENT-12 Art. 3 ("a = 0,5 → R$ 40"); ENT-13 hipótese HL ("CPP = 20 → ≈ 27 dias"); 02-validacao-G3 (linha da conta) | Opção 1, mesmo critério do G4: exemplos removidos; fica só a fórmula, com comentário do orquestrador |
| 8 | A validação dizia que nenhuma conta dependia de fonte secundária | `02-validacao-G3.md` §5 item 3; plano, linha 14 da matriz | Corrigido: a conta de R$ 2,10 depende de fonte secundária e só apoia a AP-M5. No plano: "limiar de aprendizado `PÚBLICO` secundário; conferir na Central de Ajuda antes da D7" |

**Extra (sugestão 3 do auditor):** no plano, "150 ÷ 30" passou a "150 pedidos ÷ 30 dias".

## Sugestões opcionais não aplicadas (para decisão de Eliasaf)
1. Usar a mesma notação "≈ 32,90" nas ENT-11, -12, -13, -14 e no PED-15. Hoje só o plano foi obrigado.
2. Completar as linhas que faltam na seção 5 (justificativas): ENT-12 rec. 8; ENT-13 rec. 4, 11 e 12; ENT-14 rec. 3 e 9.
3. ENT-11, funil: rotular os ~30 como "declarados; D1 pendente".
4. Governança, fora de `clients/`: fazer o log distinguir pedidos de permissão e negativas do harness (pendência B4, igual à da rodada 0).
5. CHANGELOG: registrar a correção do nicho ("pedir avaliação a todos"). Fica fora de `clients/` e não foi editado.
