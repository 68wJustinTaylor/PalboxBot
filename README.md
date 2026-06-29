# PalboxBot

A custom Discord bot and community platform built for **Palbox Online**.

> **Status:** 🚧 Active Development

---

# Overview

PalboxBot is the official Discord bot powering the **Palbox Online** community. It provides immersive onboarding, persistent citizen profiles, community engagement systems, server automation, and will eventually integrate directly with the Palworld dedicated server.

Rather than functioning as a traditional utility bot, PalboxBot is designed to reinforce the identity and progression of every community member—from their first day as a **New Arrival** to becoming a recognized **Citizen**, **Champion**, and beyond.

---

## Current Features

### Community Onboarding

- 👋 Automatic Welcome Embeds
- 🌱 Automatic New Arrival role assignment
- ✅ Rules acceptance verification
- 🏕️ Automatic promotion to Settler
- 🎉 Settler congratulations embeds

### Citizen System

- ✅ Citizen Registration (`.register`)
- 🪪 Citizen Passports (`.passport`)
- ⭐ Community Stars
- 👑 Automatic Discord Community Rank Detection

### Community Features

- 🏆 Interactive Community Stars Leaderboard (`.starslb`)
- ⭐ Award Community Stars (`.stars @member`)
- ⏳ 12-hour cooldown enforcement
- 📄 Paginated leaderboard with interactive buttons

### Infrastructure

- 🗄️ SQLite Database
- 🧱 Layered Architecture (Commands → Services → Repository → Database)
- 📝 Structured Logging
- ⚙️ Centralized Configuration
- 🎨 Centralized Embed Styling

---

## Current Commands

```text
.ping
.register
.passport
.stars @member
.starslb
```

---

# Community Progression

Every player progresses naturally through the community.

```text
🌱 New Arrival
        │
        ▼
🏕️ Settler
        │
        ▼
🪪 Citizen
        │
        ▼
⭐ Community Member
        │
        ▼
👑 Event Champion
```

---

# Planned Features

## Citizen System

- Citizen Titles
- Event Titles

## Community

- King of the Hill Events
- Fortress Raid Events
- Event Win Tracking
- Community Leaderboards
- Seasonal Rankings

## Palworld Integration

- Live Server Status
- Online Player List
- Server Statistics
- Economy Integration
- Guild Tracking

---

# Project Structure

```text
PalboxBot/

├── assets/
├── cogs/
├── core/
├── data/
├── logs/
├── models/
├── repositories/
├── services/
├── utils/

├── .env
├── .gitignore
├── bot.py
├── CHANGELOG.md
├── README.md
└── requirements.txt
```

---

# Architecture

PalboxBot follows a layered architecture.

```text
Discord
    │
    ▼
Cogs (Commands & Events)
    │
    ▼
Services
    │
    ▼
Repositories
    │
    ▼
SQLite Database
```

This separation keeps Discord, business logic, and database operations independent, maintainable, and easy to expand.

---

# Technology Stack

- Python 3.12
- discord.py
- SQLite
- Git
- Visual Studio Code

---

# Development Philosophy

PalboxBot is developed using modern software engineering principles.

- Separation of Concerns
- Layered Architecture
- Repository Pattern
- Modular Design
- Semantic Versioning
- Git-Based Development
- Continuous Documentation
- User Experience First

---

# Roadmap

## v0.8.x – Community Events

- King of the Hill Events
- Fortress Raid Events
- Event Winner Tracking
- Temporary Champion Titles
- Automatic Title Assignment & Expiration
- Event Administration Commands

---

## v0.9.x – Palworld Integration

- Dedicated Server Status
- Online Player List
- Server Performance Monitoring
- Automatic Server Announcements
- Scheduled Restarts & Notifications

---

## v1.0 – Community Platform

- Live Community Dashboard
- In-Game Economy Integration
- Guild Management
- Community Statistics
- Administrative Tools
- Public REST API (Future)