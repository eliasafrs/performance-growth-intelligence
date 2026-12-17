# Isolamento de clientes

- Cada cliente tem um diretório próprio em `clients/{slug}/`. O slug usa letras minúsculas, números e hífens.
- **Uma sessão trabalha com um único cliente.** Ao tocar o primeiro arquivo de um cliente, a sessão fica vinculada a ele; tocar outro cliente na mesma sessão é bloqueado. **[hook]** Para trocar de cliente, encerre a sessão e abra outra.
- `clients/_template/` não é cliente e pode ser lido em qualquer sessão.
- Nunca copiar dados, estratégias, criativos, mensagens, públicos ou resultados de um cliente para outro.
- Aprendizados que valem para vários clientes vão para `niches/` ou `knowledge/` **generalizados e sem identificação** (sem nomes, números absolutos ou dados que permitam reconhecer o cliente), e só com aprovação do responsável.
- Comparações entre clientes só com dados agregados e anonimizados, e só quando o responsável pedir.
- Credenciais e acessos também são separados por cliente: variáveis do `.env` com o prefixo do cliente.
- Conectores de plataforma (ADR 0005): os IDs das contas de cada cliente ficam em `clients/{cliente}/TRACKING.md`, e a sessão só consulta as contas do cliente a que está vinculada, mesmo que o login enxergue outras.
