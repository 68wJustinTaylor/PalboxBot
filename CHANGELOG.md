# Changelog

All notable changes to this project will be documented in this file.

The format is based on **Keep a Changelog**, and this project adheres to **Semantic Versioning**.

---

## [0.8.0] - 2026-07-06

### Added

#### Economy Foundation
- Added the PalCredits economy system.
- Added persistent economy accounts for every registered citizen.
- Added economy transaction history tracking.
- Added `.palbank` for viewing PalCredits balances.
- Added `.palbank @member` for viewing another citizen's balance.
- Added `.palbank transfer` for player-to-player transfers.
- Added `.work` for earning PalCredits.
- Added 8-hour cooldown enforcement for `.work`.

#### Architecture
- Added `EconomyRepository`.
- Added `EconomyService`.
- Added `EconomyTransaction` model.
- Added `TransactionType` model.
- Added reusable `EconomyView` embed builder.

### Changed

- Standardized economy embeds using the global `settings.EMBED_COLOR`.
- Expanded layered architecture to support the PalCredits economy.
- Continued separating presentation, business logic, and persistence.

---

## [0.7.0] - 2026-06-28

### Added

#### Community Onboarding
- Automatic 🌱 New Arrival role assignment for new Discord members.
- Branded welcome embed introducing new members to Palbox Online.
- Automatic rules acceptance detection using the official rules message.
- Automatic promotion from 🌱 New Arrival to 🏕️ Settler after accepting the rules.
- Branded congratulations embed celebrating new Settlers.

#### Configuration
- Added centralized Discord onboarding configuration through `.env`.
- Added configurable Welcome Channel, Rules Channel, Rules Message, and role IDs.
- Added centralized embed color configuration (`settings.EMBED_COLOR`).

### Improved

- Standardized embed styling across all PalboxBot features.
- Enhanced the new member onboarding experience with guided community progression.
- Refactored embeds to eliminate hardcoded branding colors.
- Expanded logging for onboarding events and automatic role assignments.

---

## [0.6.0] - 2026-06-28

### Added
- Added Community Star awarding with the `.stars` command.
- Added Community Star cooldown system (12-hour cooldown).
- Added validation preventing self-star and bot-star abuse.
- Added `StarRepository` and `StarService`.
- Added interactive paginated Community Stars leaderboard (`.starslb`).
- Added owner-only leaderboard controls using Discord UI Views.
- Added `star_awards` database table for persistent Community Star tracking.

### Changed
- Refactored Community Stars into their own repository and service layer.
- Updated database initialization to support Community Star tracking.
- Improved project architecture with dedicated leaderboard UI components.

---

## [0.5.0] - 2026-06-28

### Added
- Community Stars system for registered citizens.
- Community Rank detection based on Discord roles.
- Current Title placeholder on citizen passports.
- Event Titles placeholder on citizen passports.

### Changed
- Renamed **Reputation** to **Stars** throughout the project.
- Redesigned the citizen passport layout for improved readability.
- Updated citizen profile structure to better reflect Palbox Online's community progression.
- Refactored passport fields to support future event titles and community features.

### Removed
- Removed Discord trading references from citizen passports.
- Removed achievement placeholders in favor of event-based titles.

---

## [0.4.0] - 2026-06-26

### Added
- Added `.passport` command for viewing citizen profiles.
- Added player lookup functionality to `PlayerRepository`.
- Added player retrieval service to `PlayerService`.
- Added citizen passport embed with Discord avatar.
- Added formatted registration date display.

### Changed
- Changed registration embed label from **Player** to **Citizen**.
- Improved registration date formatting to a human-readable format.
- Continued layering architecture between Commands → Services → Repository → Database.

---

## [0.3.0] - 2026-06-24

### Added
- SQLite database integration.
- Automatic database initialization during application startup.
- Automatic creation of the `players` table.
- Centralized database management.
- Layered application architecture.
- Foundation for the Repository pattern.
- Foundation for the Player data model.
- Improved startup sequence with database initialization before cog loading.

### Changed
- Refactored project structure to support future models, repositories, and services.
- Updated project documentation to reflect the new architecture and data layer.

---

## [0.2.0] - 2026-06-24

### Added
- Cog-based architecture.
- Configuration management.
- Centralized logging.
- Prefix command system (`.command`).

### Changed
- Refactored bot startup to support dynamic cog loading.
- Moved configuration and logging into dedicated modules.

---

## [0.1.0] - 2026-06-24

### Added
- Initial Discord bot framework.
- Discord API integration.
- `.ping` command.
- Virtual environment configuration.
- Git repository initialization.
- Initial project documentation.
- Initial project structure.