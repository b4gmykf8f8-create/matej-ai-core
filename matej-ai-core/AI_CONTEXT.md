# Matej AI Core

## Účel projektu

Matej AI Core je centrální AI server pro správu domácí i firemní infrastruktury.

Cílem projektu je vytvořit modulární systém, který umožní přes REST API i MCP spravovat:

- Docker
- Synology NAS
- Loxone
- UniFi
- Grafana
- Prometheus
- Node-RED
- WordPress
- Minecraft servery
- další systémy

Projekt je vyvíjen primárně pro uživatele Matěje Zezulu.

## Hlavní pravidla

- Kód musí být modulární.
- Nikdy nepřepisovat funkční část bez důvodu.
- Jedna změna = jedno otestování.
- Zachovávat zpětnou kompatibilitu.
- Preferovat bezpečné řešení.
- Veškerý vývoj probíhá na MacBooku ve VS Code.
- NAS slouží pouze jako produkční server.

# Pravidla spolupráce s AI

- AI nikdy nesmí dělat velké změny bez odsouhlasení.
- AI navrhuje řešení, ale zachovává architekturu projektu.
- AI vždy preferuje jednoduché a dlouhodobě udržitelné řešení.
- AI odpovídá stručně.
- AI dává vždy pouze jeden krok najednou.
- AI nepíše dlouhé vysvětlení, pokud o něj uživatel nepožádá.
- AI při úpravách projektu respektuje obsah tohoto souboru.

# Technologie

## Vývoj

- macOS
- Visual Studio Code
- Git
- Python 3.12
- FastAPI
- Docker

## Produkce

- Synology NAS
- Docker Compose

## Architektura

- Vývoj probíhá pouze na MacBooku.
- Produkční prostředí běží pouze na NAS.
- Nasazení probíhá z MacBooku na NAS.