#!/usr/bin/env bash
# Шрифты DejaVu для Debian и Ubuntu. Курсив лежит в пакете extra.
set -euo pipefail
sudo apt-get update -q
sudo apt-get install -y fonts-dejavu-core fonts-dejavu-extra build-essential zlib1g-dev
