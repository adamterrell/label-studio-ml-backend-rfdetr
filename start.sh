#!/bin/bash

# Execute the gunicorn command
# Use the package-qualified module path so gunicorn can import the app when run from the repo root.
exec gunicorn --bind :${PORT:-9090} --workers ${WORKERS:-1} --threads ${THREADS:-4} --timeout 0 rfdetr_ml_backend._wsgi:app