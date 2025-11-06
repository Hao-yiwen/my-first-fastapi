# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a FastAPI application built using the MVC (Model-View-Controller) architecture pattern. The project uses UV for package management and follows a clean separation of concerns.

## Development Commands

### Setup and Dependencies
```bash
# Install/sync dependencies
uv sync
```

### Running the Application
```bash
# Start the development server (recommended)
uv run python main.py

# Alternative (if virtual environment is activated)
python main.py
```

The server runs on http://localhost:8000 with auto-reload enabled.

### Access Points
- Main page: http://localhost:8000
- API endpoint: http://localhost:8000/api/hello?name=YourName
- Interactive API docs: http://localhost:8000/docs

## Architecture

This project follows a strict MVC pattern:

### Application Entry Point
- `main.py` (root): Server startup entry point using uvicorn
- `app/main.py`: FastAPI application factory and router registration

### MVC Layers

**Models** (`app/models/`)
- Define Pydantic models for request/response validation
- Example: `HelloResponse` model with `message` and `status` fields

**Views** (`app/views/`)
- Contains HTML templates returned as strings
- `templates.py` provides template functions like `get_index_html()`
- Templates include embedded CSS and JavaScript

**Controllers** (`app/controllers/`)
- Define FastAPI routers and endpoint handlers
- `api_controller.py`: API routes with `/api` prefix
- `page_controller.py`: Page routes returning HTML responses
- Each controller exports a `router` that gets registered in `app/main.py`

### Router Registration Flow
1. Controllers define routers with `APIRouter()`
2. Controllers export routers via `__init__.py`
3. `app/main.py` imports and registers routers via `app.include_router()`
4. Router registration order matters - page routes are registered before API routes

### Utilities
- `app/utils/`: Common utility functions
- Utilities are imported in controllers when needed

## Key Conventions

- All API routes use the `/api` prefix
- Response models are defined using Pydantic for automatic validation and documentation
- HTML views are returned as strings from template functions, not template files
- Controllers use async handlers (`async def`)
- The application instance is created via the `create_app()` factory function
