# Changelog

All notable changes to this project will be documented in this file.

The format is based on **Keep a Changelog**, and this project adheres to **Semantic Versioning**.

---

## [0.4.0] - 2026-06-26

### Added
- Added `.passport` command for viewing citizen profiles.
- Added player lookup functionality to `PlayerRepository`.
- Added player retrieval service to `PlayerService`.
- Added citizen passport embed with Discord avatar.
- Added formatted registration date display.

### Improved
- Changed registration embed label from "Player" to "Citizen".
- Improved registration date formatting to a human-readable format.
- Continued layering architecture between Commands → Services → Repository → Database.

---

## [0.3.0] - 2026-06-24

### Added
- SQLite database integration
- Automatic database initialization during application startup
- Automatic creation of the `players` table
- Centralized `DatabaseManager`
- Layered application architecture
- Foundation for the Repository Pattern
- Foundation for the Player data model
- Improved startup sequence with database initialization before cog loading

### Changed
- Refactored project structure to support future models, repositories, and services.
- Updated project documentation to reflect the new architecture and data layer.

---

## [0.2.0] - 2026-06-24

### Added
- Cog-based architecture
- Configuration management
- Centralized logging
- Prefix command system (`.command`)

### Changed
- Refactored bot startup to support dynamic cog loading.
- Moved configuration and logging into dedicated modules.

---

## [0.1.0] - 2026-06-24

### Added
- Initial Discord bot framework
- Discord API integration
- `.ping` command
- Virtual environment configuration
- Git repository initialization
- Project documentation
- Initial project structure