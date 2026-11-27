<div align="center">

# 🅿️ Smart Parking AI
### Plataforma Inteligente (ERP) de Gerenciamento de Estacionamentos com Visão Computacional, IoT e Inteligência Artificial

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.x-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![YOLOv11](https://img.shields.io/badge/AI-YOLOv11%20%7C%20OpenCV-FF6F00?style=for-the-badge&logo=opencv&logoColor=white)](https://ultralytics.com/)
[![Next.js](https://img.shields.io/badge/Next.js-React-000000?style=for-the-badge&logo=next.js&logoColor=white)](https://nextjs.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-PostGIS-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

*Não é apenas um detector de vagas. É um ecossistema ERP completo e multiempresa para Smart Cities, mobilidade urbana e gestão preditiva de estacionamentos.*

[Arquitetura](#-arquitetura-do-sistema) •
[Funcionalidades](#-funcionalidades-principais) •
[Stack Tecnológica](#-stack-tecnológica) •
[API REST](#-endpoints-da-api-rest) •
[Instalação](#-como-executar-o-projeto) •
[Roadmap](#-roadmap-de-evolução)

</div>

---

## 🎯 Visão Geral

O **Smart Parking AI** é uma plataforma Full Stack projetada para transformar estacionamentos convencionais em operações inteligentes, automatizadas e orientadas a dados. 

Utilizando pipelines de **Visão Computacional (OpenCV + YOLOv11)**, **Reconhecimento Óptico de Caracteres (OCR)**, **Machine Learning preditivo** e **IoT (ESP32 / RFID / Cancelas)**, o sistema monitora vagas em tempo real via WebSockets, identifica características detalhadas dos veículos, gerencia reservas com QR Code, processa pagamentos digitais e fornece dashboards executivos de alta precisão.

---

## 🏗️ Arquitetura do Sistema

O fluxo de processamento opera de forma distribuída e assíncrona, garantindo baixa latência na atualização da interface e alta escalabilidade multiempresa:

```mermaid
flowchart LR
    A[📷 Câmeras IP / RTSP] --> B[👁️ OpenCV + YOLOv11]
    B --> C[🔤 ByteTrack + EasyOCR]
    C --> D[⚡ API Django REST + Channels]
    E[📡 IoT / ESP32 / RFID] --> D
    D --> F[(🐘 PostgreSQL + PostGIS)]
    D --> G[(🔴 Redis Cache / Celery)]
    D <--> H[🔌 WebSockets Real-Time]
    H --> I[🖥️ Dashboard Web Next.js]
    H --> J[📱 App Mobile]

smart-parking/
├── backend/                  # Core da API, regras de negócio e WebSockets
│   └── apps/
│       ├── accounts/         # Autenticação JWT, RBAC e gestão multiempresa
│       ├── parking/          # Estacionamentos, setores, vagas e tarifas
│       ├── ai/               # Pipelines OpenCV, YOLOv11, OCR e predição ML
│       ├── vehicles/         # Cadastro, classificação (marca/modelo/cor) e placas
│       ├── payments/         # PIX, Cartão, Wallets, assinaturas e fluxo de caixa
│       ├── analytics/        # Métricas, KPIs, séries temporais e relatórios
│       ├── alerts/           # Notificações (WhatsApp, Telegram, E-mail, Push)
│       └── core/             # Configurações globais, middlewares e utilitários
├── frontend/                 # Interface Web moderna (Dark Mode / Glassmorphism)
├── mobile/                   # Aplicativo do motorista (Flutter / React Native)
├── docker/                   # Dockerfiles, Nginx e configurações de containers
├── docs/                     # Diagramas, documentação da API e especificações
├── scripts/                  # Scripts de automação, seeds e treinamento de modelos
└── tests/                    # Testes unitários, integração e carga
