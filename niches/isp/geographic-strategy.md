# Estratégia geográfica — Provedor de internet

> Diferencial obrigatório da especificação (item 5.2). Sem lista de cobertura confirmada e datada, nada daqui é aplicado.

## 1. Tabela de regiões
Menor unidade que o provedor consegue manter atualizada: caixa, rua ou CEP; bairro só quando a cobertura é completa.

| Região | Cobertura (completa, parcial, prevista) | Data da confirmação | HP | HC | Penetração | Portas livres | Vendas 90 d | Cancelados 90 d | Fila de instalação | Concorrentes |
|---|---|---|---|---|---|---|---|---|---|---|

- Penetração = HC ÷ HP. Vendável = portas livres, não HP − HC.
- Grupo com poucos assinantes é unido ao vizinho antes de sair em relatório.

## 2. Matriz de decisão
| | Portas livres e instalação em dia | Caixa cheia, fila longa ou rede com problema |
|---|---|---|
| **Penetração baixa** | **Acelerar**: anúncio local, porta a porta, parceiro | **Corrigir**: ampliar caixa, equipe ou qualidade antes de anunciar |
| **Penetração alta** | **Defender**: upgrade, adicional, indicação, retenção | **Esperar**: atender a base; aquisição só por indicação |

"Baixa" e "alta" são relativas à mediana das regiões **maduras do próprio provedor** (com pelo menos 12 meses de rede), não a benchmark externo.

## 3. Ordem dentro de "Acelerar"
Pontuar de 1 a 5, com justificativa: portas livres · folga na agenda · margem por assinante · reputação local · fraqueza do concorrente (com fonte) · interesse registrado de quem pediu e não tinha cobertura.
Desempate: a região onde é mais rápido instalar.

## 4. Viabilidade: cinco respostas
| Resultado | O que dizer | O que registrar | Próxima ação |
|---|---|---|---|
| Viável | "Temos cobertura no seu endereço." | Caixa, data | Plano e agenda |
| Viável após visita | "A rede chega na sua rua; falta confirmar o ponto." | Motivo da dúvida | Visita com data |
| Caixa cheia | "Sua rua é atendida, mas não temos vaga agora." Sem prometer data | Caixa, demanda | Avisar engenharia; lista com consentimento |
| Sem rede, com previsão | Só a previsão oficial do provedor | Região, interesse | Lista com consentimento |
| Sem rede, sem previsão | "Hoje não atendemos aí." | Região, interesse | Encerrar com cordialidade |

Validade: consulta antiga é refeita antes de assinar. O prazo é definido pelo provedor.

## 5. Da matriz para a mídia
- Incluir somente regiões "Acelerar"; excluir as demais por nome, CEP ou ponto no mapa, conforme a plataforma permitir (conferir na documentação).
- O alcance por raio ou localização é aproximado e pega vizinhos: o texto do anúncio pede a consulta do endereço.
- Cobertura parcial → "Consulte seu endereço no {bairro}", nunca "Chegamos no {bairro}".
- Uma página ou mensagem por região quando a oferta muda; o código de origem leva a região.
- Pausar a região quando: portas acabarem, fila passar do prazo prometido ou houver falha de rede.

## 6. Expansão
Priorizar regiões com pedidos registrados sem cobertura, continuidade da rede existente, densidade de domicílios e concorrência fraca. A decisão de obra é da engenharia e do dono; o marketing entrega a demanda contada.

## 7. Fontes públicas úteis
| Fonte | Uso | Limite |
|---|---|---|
| Anatel, painel PERT (https://informacoes.anatel.gov.br/paineis/pert) | Banda larga por município e tecnologia | Não desce a bairro com segurança; painel não aberto nesta verificação (descrição de fonte secundária, 2026-12-29) |
| Dados abertos da Anatel (https://www.gov.br/anatel/pt-br/dados/dados-abertos) | Acessos por prestadora e velocidade | Conferir atualização e recorte de cada conjunto (2026-12-29) |
| IBGE | Domicílios e renda por setor | Data do censo |
| Avaliações públicas | Queixas por região | Amostra enviesada |
