FROM python:3.11-slim
WORKDIR /usr/src/app

# 빌드 도구 & OpenSSL & Rust 추가 (cryptography 빌드용)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libssl-dev pkg-config rustc cargo \
 && rm -rf /var/lib/apt/lists/*

# 최신 pip/setuptools/wheel로 업그레이드 (미리 휠 받기 쉬움)
RUN python -m pip install --no-cache-dir --upgrade pip setuptools wheel

COPY requirements.txt .
# cryptography가 있다면 이 시점에 설치
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
EXPOSE 8000
