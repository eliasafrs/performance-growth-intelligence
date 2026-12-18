#!/usr/bin/env bash
# Instala o Chatwoot num servidor Ubuntu 22.04/24.04 (amd64 ou arm64). ADR 0007.
# Uso: sudo DOMINIO=atendimento.exemplo.com.br bash instalar.sh
# Antes: o DNS de $DOMINIO aponta (registro A) para o IP público do servidor, e as portas 80/443 estão liberadas.
set -euo pipefail
: "${DOMINIO:?Informe DOMINIO=atendimento.seudominio.com.br}"
cd "$(dirname "$0")"

if ! command -v docker >/dev/null; then
  apt-get update -y
  apt-get install -y ca-certificates curl
  install -m 0755 -d /etc/apt/keyrings
  curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" > /etc/apt/sources.list.d/docker.list
  apt-get update -y
  apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
fi

# Swap de 2 GB (o Chatwoot pede ao menos 1 GB para atualizações).
if ! swapon --show | grep -q '/swapfile'; then
  fallocate -l 2G /swapfile && chmod 600 /swapfile && mkswap /swapfile && swapon /swapfile
  echo '/swapfile none swap sw 0 0' >> /etc/fstab
fi

# Firewall do Ubuntu da Oracle: libera 80 e 443 (a lista de segurança da VCN também precisa liberar).
if command -v iptables >/dev/null; then
  for p in 80 443; do
    iptables -C INPUT -p tcp --dport $p -j ACCEPT 2>/dev/null || iptables -I INPUT 6 -p tcp --dport $p -j ACCEPT
  done
  command -v netfilter-persistent >/dev/null && netfilter-persistent save || true
fi

if [ ! -f .env ]; then
  gerar() { openssl rand -hex "$1"; }
  sed -e "s|atendimento.SEU-DOMINIO.com.br|${DOMINIO}|g" \
      -e "s|SECRET_KEY_BASE=GERADO|SECRET_KEY_BASE=$(gerar 64)|" \
      -e "s|POSTGRES_PASSWORD=GERADO|POSTGRES_PASSWORD=$(gerar 24)|" \
      -e "s|REDIS_PASSWORD=GERADO|REDIS_PASSWORD=$(gerar 24)|" env.exemplo > .env
  chmod 600 .env
fi

docker compose pull
docker compose run --rm rails bundle exec rails db:chatwoot_prepare
docker compose up -d
echo "Pronto. Abra https://${DOMINIO} para criar o usuário administrador."
