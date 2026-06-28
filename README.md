# PalboxBot

A custom Discord bot and community platform built for **Palbox Online**.

> **Status:** 🚧 Active Development

---

# Overview

PalboxBot is designed to be more than a traditional Discord bot. It serves as the digital backbone of the **Palbox Online** community by providing citizen registration, digital passports, community progression, and a foundation for future event management and Palworld server integration.

Rather than replacing in-game systems, PalboxBot complements them by giving players a persistent community identity and rewarding participation through events, titles, and community recognition.

---

## Current Features

- ✅ Citizen Registration (`.register`)
- 🪪 Citizen Passports (`.passport`)
- ⭐ Community Stars (`.stars`)
- 🏆 Interactive Community Stars Leaderboard (`.starslb`)
- 👑 Discord Community Rank Detection
- 🗄️ SQLite Database
- 🧱 Layered Architecture (Commands → Services → Repository → Database)
- 📝 Structured Logging
- ⚙️ Centralized Configuration

## Current Commands

```text
.ping
.register
.passport
.stars @user
.starslb
```

---

# Planned Features

## Community

- ⭐ Community Star System
- 👑 Current Event Titles
- 🏆 Event Title History
- 🎉 Community Event Management
- 📅 Event Scheduling
- 📊 Community Leaderboards
- 🤝 Community Statistics

## Palworld Integration

- 🌐 Server Status
- 👥 Online Player List
- 📢 Automated Restart Notifications
- 🔔 Server Announcements

## Future Expansion

- 📅 Event Scheduling
- 🏅 Seasonal Events
- 🎁 Community Rewards
- 📈 Community Analytics
- 🌍 Web Dashboard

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

PalboxBot follows a layered architecture to separate Discord interactions, business logic, and data access.

```text
Discord
    │
    ▼
Cogs (Commands)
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

This architecture makes the project easier to maintain, test, and expand as new systems are introduced.

---

# Technology Stack

- Python 3.12
- discord.py
- SQLite
- Git
- Visual Studio Code

---

# Development Philosophy

PalboxBot is built using modern software engineering principles:

- Separation of Concerns
- Layered Architecture
- Repository Pattern
- Modular Design
- Semantic Versioning
- Git-Based Development
- Continuous Documentation

---

# Roadmap

## ✅ Milestone 1 – Project Foundation

- Discord Bot Setup
- Prefix Commands
- Virtual Environment
- Git Repository

## ✅ Milestone 2 – Core Architecture

- Cog Architecture
- Configuration Manager
- Logging Infrastructure

## ✅ Milestone 3 – Data Layer

- SQLite Integration
- Player Model
- Repository Pattern
- Service Layer

## ✅ Milestone 4 – Citizen System

- Citizen Registration
- Citizen Passports
- Community Stars
- Community Rank Detection

## ✅ Milestone 5 – Community Stars

- Community Star System
- 12-Hour Star Cooldown
- Community Star Validation
- Interactive Paginated Leaderboard
- Owner-Only Leaderboard Controls

## 🚧 Upcoming Milestones

- Event Title System
- Community Events
- Server Status Integration
- Palworld Server Automation
- Web Dashboard