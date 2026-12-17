# Política de aprovação

## Os seis níveis de ação

| Nível | Ação | Na Fase 1 |
|---|---|---|
| 1 | **Analisar**: ler dados, diagnosticar | Permitido |
| 2 | **Recomendar**: propor estratégia e ações | Permitido |
| 3 | **Preparar alteração**: escrever a alteração exata, pronta para aplicar (estrutura de campanha, mensagem, regra de CRM) | Permitido, sempre como documento |
| 4 | **Solicitar aprovação**: apresentar a alteração preparada ao responsável | Permitido |
| 5 | **Executar**: aplicar a alteração em sistema externo | **Bloqueado** **[hook]** |
| 6 | **Verificar resultado**: conferir o efeito da execução | Sobre dados fornecidos pelo usuário ou lidos pelos conectores oficiais (ADR 0005) |

## O que é ação de execução
Qualquer coisa que altere algo fora do repositório: criar, pausar ou editar campanhas, anúncios, públicos, orçamentos ou lances; enviar mensagens a leads ou clientes; criar ou mover registros no CRM; publicar conteúdo; alterar tags ou pixels; enviar eventos de conversão (Conversions API, conversões offline).

Ler dados pelos conectores oficiais (ADR 0005) é nível 1 (analisar), não execução.

## Como uma alteração é preparada (nível 3)
Toda alteração preparada é um documento em `clients/{cliente}/history/` contendo:
1. O que muda, onde (conta, campanha, conjunto, anúncio, pipeline) e o valor antes e depois.
2. Por que, com a entrega do especialista que a recomendou.
3. Risco e como desfazer.
4. Indicador que vai provar se funcionou e quando será verificado.

## Como uma aprovação é registrada (nível 4)
O responsável aprova por escrito. O registro fica em `clients/{cliente}/history/approvals/APR-AAAAMMDD-nn.md` (modelo em `clients/_template/history/approvals/`), com `status: aprovado`, `acao`, `valido_ate` e `aprovado_por`.

Regras:
- Uma aprovação vale só para a ação exata descrita. Aprovar "reestruturar campanhas" não aprova mudar orçamento.
- Aprovações expiram na data de `valido_ate`.
- Agentes nunca criam registros de aprovação com `status: aprovado`. Só o responsável muda o status.

## Na Fase 1
A execução está desligada em `.claude/hooks/execution-policy.json`. Mesmo com aprovação registrada, ações de execução são bloqueadas. Ligar a execução exige decisão do responsável e um ADR.
