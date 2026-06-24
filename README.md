# PalboxBot

A custom Discord bot and community platform built for **Palbox Online**.

> **Status:** 🚧 Active Development

---

# Overview

PalboxBot is designed to be more than a traditional Discord bot. It serves as the foundation for the **Palbox Online** community by providing player profiles, trading tools, reputation tracking, server automation, event management, and future Palworld server integration.

---

# Current Features

- ✅ Discord Bot Framework
- ✅ Prefix Command System (`.command`)
- ✅ Cog-Based Architecture
- ✅ Centralized Configuration Management
- ✅ Centralized Logging
- ✅ Automatic SQLite Database Creation
- ✅ Automatic Database Initialization
- ✅ Git Version Control
- ✅ Changelog Tracking

Current Commands:

```text
.ping
```

---

# Planned Features

## Player System

- Player Registration
- Palbox Passport
- Reputation System
- Community Statistics

## Trading

- Trading Post
- Trader Reputation
- Marketplace Listings

## Palworld

- Breeding Database
- Pal Registry
- Boss Tracking
- Server Status
- Online Player List

## Community

- Event Management
- Achievement System
- Leaderboards
- Auto Roles

---

# Project Structure

```text
PalboxBot/

├── assets/
├── cogs/
├── core/
├── data/
├── database/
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

This separation keeps Discord, business logic, and database operations independent and maintainable.

---

# Technology Stack

- Python 3.12
- discord.py
- SQLite
- Git
- Visual Studio Code

---

# Development Philosophy

PalboxBot is being developed using modern software engineering principles:

- Separation of Concerns
- Layered Architecture
- Repository Pattern
- Modular Design
- Semantic Versioning
- Git-Based Development
- Continuous Documentation

---

# Roadmap

## Milestone 1 ✅
- Discord Bot Setup
- Prefix Commands
- Virtual Environment
- Git Repository

## Milestone 2 ✅
- Cog Architecture
- Configuration Manager
- Logging Infrastructure

## Milestone 3 🚧
- SQLite Integration
- Player Model
- Repository Pattern

## Future Milestones

- Player Profiles
- Trading System
- Reputation
- Achievements
- Event System
- Palworld Server Integration
- Dashboard