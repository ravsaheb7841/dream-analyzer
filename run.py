#!/usr/bin/env python3
"""
Dream Analyzer - Main Application Entry Point
"""

from app import create_app  # __init__.py madhe create_app define asel mhanun

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
