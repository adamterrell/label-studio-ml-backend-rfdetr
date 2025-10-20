# FROM pytorch/pytorch:2.6.0-cuda12.6-cudnn9-runtime
FROM debian:trixie-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_CACHE_DIR=/.cache \
    PIP_BREAK_SYSTEM_PACKAGES=1 \
    MKL_THREADING_LAYER=GNU \
    PORT=9090

# Install linux packages
RUN apt update \
    && apt install --no-install-recommends -y gcc git zip unzip wget curl htop \
    libgl1 libglib2.0-0 libpython3-dev gnupg g++ libusb-1.0-0 libsm6 python3-pip

RUN apt upgrade --no-install-recommends -y openssl tar

# Create working directory
WORKDIR /app

# Install pip packages
COPY requirements.txt .
RUN --mount=type=cache,target=${PIP_CACHE_DIR},sharing=locked \
    pip3 install -r requirements.txt

WORKDIR /app

COPY . ./

RUN chmod +x /app/start.sh

CMD ["/bin/bash", "/app/start.sh"]