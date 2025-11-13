# Python Subprojects

This directory contains Python-based subprojects for Trilium Notes.

## Projects

### Gomoku (`gomoku/`)

A Gomoku (Five in a Row) game engine with AI support.

- **Location**: `python/gomoku/`
- **Documentation**: See `python/gomoku/README.md`
- **Language**: Python 3.8+
- **Build System**: setuptools with pyproject.toml

#### Quick Start

```bash
cd python/gomoku
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e .
python -m gomoku
```

## Project Structure

Each Python subproject follows a standard src-layout structure:

```
python/
├── README.md           # This file
└── <project>/
    ├── pyproject.toml  # Project metadata and dependencies
    ├── setup.cfg       # Additional setuptools configuration
    ├── README.md       # Project-specific documentation
    ├── .gitignore      # Python-specific ignores
    └── src/
        └── <package>/  # Package source code
            ├── __init__.py
            ├── __main__.py
            └── ...
```

## Integration with Trilium

These Python subprojects are completely independent of the main pnpm workspace and can be developed, tested, and deployed separately. They do not interfere with the TypeScript/JavaScript monorepo structure.

## Development Guidelines

1. **Virtual Environments**: Always use virtual environments (`.venv/`) for development
2. **Type Hints**: All code should include type hints
3. **Docstrings**: All public APIs should have docstrings
4. **Testing**: Include tests in a `tests/` directory
5. **Configuration**: Use `pyproject.toml` for modern Python packaging

## Dependencies

Each project manages its own dependencies through its `pyproject.toml` file. Install dependencies with:

```bash
pip install -e ".[dev]"  # Install with development dependencies
```
