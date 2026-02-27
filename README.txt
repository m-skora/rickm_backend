Rick and Morty Backend

Simple backend for the Rick and Morty API with additional endpoints:

1. /search
   - Searches for characters, locations, and episodes by name.
   - Parameters:
     term (required) – search keyword
     limit (optional) – maximum number of results
   - Returns a list of objects with fields: name, type, url

2. /top-pairs
   - Returns character pairs that appeared together in the most episodes.
   - Parameters:
     min – minimum number of shared episodes (default 0)
     max – maximum number of shared episodes (default 9999)
     limit – maximum number of pairs returned (default 20)
   - Returns a list of objects with fields:
     character1 (name, url), character2 (name, url), episodes

Installation and running:

1. Locally (Python 3.11+):
   pip install -r requirements.txt
   uvicorn main:app --reload
   API available at: http://127.0.0.1:8000

2. Using Docker:
   docker build -t rick-backend .
   docker run -p 8000:8000 rick-backend
   API available at: http://localhost:8000

Tests:
   pytest tests/
   or in Docker:
   docker run -it --rm -e PYTHONPATH=/app rick-backend pytest tests

Notes:
- Backend safely handles API errors.
- Tested in Docker and locally.