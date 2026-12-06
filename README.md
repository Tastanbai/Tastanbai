<p align="center"><img src="./cards/hero.svg" width="100%" alt="Tastanbek Baidullayev — Fullstack developer"/></p>
<p align="center"><img src="./cards/graph.svg" width="100%" alt="Contributions in the last year"/></p>
<p align="center"><img src="./cards/months.svg" width="100%" alt="Monthly activity"/></p>
<p align="center">
<img src="./cards/tile-build.svg" width="32.5%" alt="Scano"/>
<img src="./cards/tile-automate.svg" width="32.5%" alt="ERP and automation"/>
<img src="./cards/tile-ai.svg" width="32.5%" alt="AI"/>
</p>

## Selected projects

> Production systems built for companies and clients. Source code is private under NDA — available for review on request.

### Media & social monitoring platform
`FastAPI` `React 19` `Next.js` `TypeScript` `PostgreSQL` `Redis` `Celery` `Taskiq` `Playwright` `Docker`

Platform that collects and analyzes publications from news media and social networks. Full-cycle development: backend, frontend, data collection, integrations and production.
- Distributed scraping system (asyncio, aiohttp, Playwright) for 10+ sources: Facebook, Instagram, WhatsApp, Telegram, VK, Threads, TikTok, YouTube, RSS and news sites
- AI Analyst module on Claude API and OpenAI-compatible providers; speech-to-text from video via Whisper
- Rate-limit and IP-block handling, parser health monitoring
- Production on 5 servers: Docker, Nginx, GitLab CI/CD; migration to Google Cloud

### ERP for a travel company
`Django 5` `PostgreSQL` `gunicorn` `Nginx` `Docker`

Single system for requests, procurement, warehouses, payments and production tasks, built from a formal specification. Mobile-friendly web app instead of a separate native app.

### Timesheet system for oilfield crews
`React` `TypeScript` `Django REST` `Celery` `Redis` `PostgreSQL`

Foremen log hours from a phone; timesheets go through an electronic sign-off chain (foreman → managers → client), are checked automatically for errors and exported to 1C. Piloted on a rotational-shift oilfield project.

### Safety training & testing service
`React` `TypeScript` `Django REST` `PostgreSQL`

Workers scan a QR code and take an occupational-safety test from their phone without registration. Random question sets, time limits, results journal and Excel export.

### School platform: canteen + library
`Django REST` `React` `MySQL` `Redis` `Nginx` `Docker`

Two modules with one account, three interface languages (KZ / RU / EN), designed for 10,000+ users. Includes an agent that collects events from Hikvision access-control terminals.

### Payments & e-commerce backend
`Django` `DRF` `FastAPI` `PostgreSQL` `MySQL`

Orders, payments, receipts and fiscalization; integrations with Kaspi, Halyk and Webkassa.

<p align="center"><sub>Cards are redrawn daily from contribution data.</sub></p>
