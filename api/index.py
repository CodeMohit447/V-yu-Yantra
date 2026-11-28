"""
Vercel Serverless Entrypoint for Vāyu Yantra (वायु यंत्र)
Exposes the FastAPI application to Vercel's Python Serverless Runtime.
"""

import os
import sys

# Add project root directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app import app
