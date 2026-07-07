# PalboxBot

A custom Discord bot and companion platform built for **Palbox Online**.

> **Status:** 🚧 Active Development

---

# Overview

PalboxBot is the official Discord bot powering the **Palbox Online** community. It provides immersive onboarding, persistent citizen profiles, community engagement systems, a persistent player economy, and will eventually integrate directly with the Palworld dedicated server.

Rather than functioning as a traditional utility bot, PalboxBot is designed to reinforce the identity and progression of every community member—from their first day as a **New Arrival** to becoming a recognized **Settler** and eventually an active participant in the Palbox Online economy.

---

# Current Features

## Community Onboarding

- 👋 Automatic Welcome Embeds
- 🌱 Automatic New Arrival role assignment
- ✅ Rules acceptance verification
- 🏕️ Automatic promotion to Settler
- 🎉 Settler congratulations embeds

---

## Citizen System

- 🪪 Citizen Registration (`.register`)
- 📜 Citizen Passports (`.passport`)
- ⭐ Community Stars
- 👑 Automatic Discord Community Rank Detection

---

## Community Features

- ⭐ Award Community Stars (`.stars @member`)
- 🏆 Interactive Community Stars Leaderboard (`.starslb`)
- ⏳ 12-hour Community Star cooldown
- 📄 Paginated leaderboard with Discord UI buttons

---

## Economy

- 🏦 PalBank (`.palbank`)
- 💰 Persistent PalCredits accounts
- 💸 Player-to-player transfers
- 🛠️ Work system (`.work`)
- ⏳ 8-hour work cooldown
- 📜 Economy transaction history
- 🎨 Standardized branded economy embeds

---

## Infrastructure

- 🗄️ SQLite Database
- 🧱 Layered Architecture (Commands → Services → Repository → Database)
- 📝 Structured Logging
- ⚙️ Centralized Configuration
- 🎨 Centralized Embed Styling

---

# Current Commands

```text
.ping

.register
.passport

.stars @member
.starslb

.palbank
.palbank @member
.palbank transfer <amount> @member

.work
```

---

# Community Progression

Every player naturally progresses through the Palbox Online community.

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

## Economy

- Account Linking
- Resource Shop
- Starter Kits
- Daily Rewards
- Tiered Work Progression
- Guild Banks

---

## Community

- Community Titles
- Event Titles
- Expanded Community Leaderboards
- Seasonal Community Challenges
- Community Statistics

---

## Palworld Integration

- Steam / Xbox / PlayStation Account Linking
- RCON Item Delivery
- Live Server Status
- Online Player List
- Server Statistics
- Guild Tracking
- Scheduled Server Announcements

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

This separation keeps Discord interactions, business logic, and database operations independent, maintainable, and easy to expand.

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
- Service Pattern
- Modular Design
- Semantic Versioning
- Git-Based Development
- Continuous Documentation
- User Experience First

---

# Roadmap

## v0.8.x – Economy Foundation

- ✅ PalCredits
- ✅ PalBank
- ✅ Work System
- ✅ Player Transfers
- 🔄 Account Linking
- 🔄 Resource Shop
- 🔄 Starter Kits
- 🔄 RCON Item Delivery

---

## v0.9.0 – Launch Candidate

- Complete Economy
- Full Palworld Integration
- Guild Management
- Community Statistics
- Administrative Tools
- Public REST API (Initial)
- Launch Readiness

---

## v1.0.0 – Palbox Online Launch

Official release of PalboxBot alongside the launch of Palbox Online.

Features include:

- Complete Economy
- Account Linking
- Resource Shop
- Starter Kits
- RCON Integration
- Guild Management
- Community Profiles
- Administrative Tools
- Community Statistics

---

# Version History

See [CHANGELOG.md](CHANGELOG.md) for a complete history of project releases and notable changes.

---

# License

This project is currently under private development for **Palbox Online**.