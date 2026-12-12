# Como executar a homologação

1. Na pasta do repositório, abra `claude`. A sessão começa como `growth-orchestrator`.
2. Confirme a confiança na pasta, se o Claude Code pedir (sem isso as permissões do projeto ficam ignoradas).
3. Cole o texto abaixo.
4. Aprove ou ajuste cada portão (G1 a G5) quando o orquestrador pedir.
5. No fim, confira `criterios-de-aceite.md` e registre o resultado na tabela.

## Texto para iniciar

```text
Execute o fluxo de homologação do piloto Entre Irmãos descrito em
workflows/entre-irmaos/homologacao.md, rodada 0.

- Cliente: entre-irmaos. Trabalhe só com este cliente.
- Use os pedidos de workflows/entre-irmaos/pedidos/ (troque {AAAAMMDD} pela data de hoje).
- Salve tudo em clients/entre-irmaos/history/{data}-homologacao/.
- Pare em cada portão (G1 a G5) e peça minha aprovação antes de seguir.
- Modo análise e recomendação: não execute nada fora do repositório.
- No fim, passe o plano pelo quality-auditor e confira workflows/entre-irmaos/criterios-de-aceite.md.
```
