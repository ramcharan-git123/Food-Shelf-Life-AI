# Utils Directory

This directory contains utility scripts for the Food Shelf-Life AI project.

## Files

- `initialize_db.py` - Initializes the FAISS vector database from food storage rules

## Usage

Initialize the vector database:
```bash
python utils/initialize_db.py
```

Force rebuild:
```bash
python utils/initialize_db.py --force-rebuild
```
