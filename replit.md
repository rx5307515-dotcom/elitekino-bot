# Overview

Elite Kino Topar Bot is a premium Telegram bot platform for sharing, rating, and managing Uzbek movies with a dark Netflix-style interface. The bot enables users to discover movies through various filters (genre, country, rating, code), rate and review films, and save favorites. Admins can add new movies by uploading .mp4 videos, with the bot guiding them through a dialog-based setup to collect movie metadata.

The project is built entirely with Python using aiogram 3.x for Telegram Bot API integration and PostgreSQL for data persistence.

## Recent Changes (November 12, 2025)
- Completed full bot implementation with all features working
- Fixed admin rating initialization: movies now show with rating_count=1 when admin adds them
- Fixed top-rated movies query to display all movies sorted by rating
- Improved movie card formatting to always show admin-provided ratings

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Bot Framework Architecture

**Technology Stack:**
- **Python 3.11+** with **aiogram 3.x** for Telegram Bot API integration
- **PostgreSQL** database via psycopg2 for persistent storage
- **Environment-based configuration** using python-dotenv for secrets management

**Core Design Decisions:**

1. **Router-Based Handler Organization**
   - Separates concerns into distinct handler modules: `start_menu`, `admin_autoadd`, `callback_logic`, `user_handlers`
   - Each router handles specific bot interaction patterns (commands, callbacks, FSM states)
   - Enables modular feature development and easier maintenance

2. **Finite State Machine (FSM) for Workflows**
   - Admin movie addition uses `AddMovieStates` for step-by-step data collection
   - User interactions use `UserStates` for code search and review submission
   - Provides structured, conversational interfaces for complex operations

3. **Database Schema Design**
   - **Movies table**: Stores core movie metadata with unique 4-character codes
   - **Reviews table**: Captures user ratings (1-10) and text feedback with foreign key relationships
   - Separates rating data from movie records to support dynamic average calculations

4. **Inline Keyboard Navigation**
   - Dark Netflix-style UI using inline keyboards for all user interactions
   - Action-based callbacks (e.g., `movie:{code}`, `rating:{code}:{value}`) for stateless navigation
   - Back-to-menu navigation preserved across all interaction flows

## TypeScript/Mastra Integration Layer

**Framework:** Mastra AI framework for agent orchestration and workflow automation

**Key Components:**

1. **Agent Architecture**
   - Example agents demonstrate LLM-powered interactions (weather agent, Harry Potter character agent)
   - Supports memory persistence via LibSQL, PostgreSQL, or Upstash
   - Configurable with system prompts, tools, and guardrails

2. **Workflow Engine**
   - Graph-based execution with suspend/resume capabilities
   - Step composition using `.then()`, `.parallel()`, and `.map()`
   - Human-in-the-loop support for multi-turn interactions

3. **Trigger System**
   - Webhook handlers for Telegram (`src/triggers/telegramTriggers.ts`)
   - Support for time-based and event-driven automations
   - Inngest integration for durable workflow execution

**Architectural Rationale:**
The dual-language architecture suggests a migration path or enhancement strategy where the Python bot handles core Telegram interactions while TypeScript/Mastra could provide AI-powered features like:
- Smart movie recommendations
- Automated content moderation
- Natural language search capabilities
- Advanced analytics workflows

# External Dependencies

## Third-Party Services

**Telegram Bot API:**
- Required: `BOT_TOKEN` for bot authentication
- Required: `ADMIN_ID` for administrative access control
- Purpose: Core messaging platform and user interface

**PostgreSQL Database:**
- Required: `DATABASE_URL` connection string
- Purpose: Persistent storage for movies, reviews, and user data
- Extension needs: Standard PostgreSQL (pgvector not currently required but available for future semantic search)

## Python Package Dependencies

**Core Bot Framework:**
- `aiogram` (3.x): Async Telegram Bot API wrapper
- `psycopg2`: PostgreSQL database adapter
- `python-dotenv`: Environment variable management

## TypeScript/Node.js Dependencies

**Mastra Framework:**
- `@mastra/core`: Core agent and workflow functionality
- `@mastra/memory`: Conversation history and semantic recall
- `@mastra/libsql`: LibSQL storage adapter
- `@mastra/pg`: PostgreSQL storage adapter
- `@mastra/inngest`: Durable workflow execution

**AI/LLM Providers:**
- `@ai-sdk/openai`: OpenAI model integration
- `@openrouter/ai-sdk-provider`: Multi-provider model routing
- `ai`: Vercel AI SDK for streaming responses

**External Integrations:**
- `@slack/web-api`: Slack API client (for potential notifications)
- `inngest`: Event-driven workflow orchestration
- `exa-js`: Web search capabilities

**Development Tools:**
- `typescript`, `tsx`: TypeScript execution
- `mastra`: CLI for development and deployment
- `prettier`: Code formatting

## Configuration Requirements

**Environment Variables (Python Bot):**
```
BOT_TOKEN=<telegram-bot-token>
ADMIN_ID=<telegram-user-id>
DATABASE_URL=<postgresql-connection-string>
```

**Environment Variables (Mastra/TypeScript):**
```
OPENAI_API_KEY=<optional-for-ai-features>
DATABASE_URL=<shared-postgresql-instance>
TELEGRAM_BOT_TOKEN=<same-as-python-bot-token>
```

**Storage Providers:**
- PostgreSQL serves as the primary database for both Python bot data and Mastra memory persistence
- LibSQL can be used as an alternative in-memory or file-based storage for development