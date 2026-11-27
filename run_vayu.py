"""
Vāyu Yantra (वायु यंत्र) - Launcher Script
Starts the FastAPI application with Uvicorn.
Access the web dashboard at: http://localhost:8000
"""

import sys
import uvicorn

if __name__ == "__main__":
    print("=" * 70)
    print("  Vāyu Yantra (वायु यंत्र) - GenAI Urban Smog & Clean Air Suite")
    print("=" * 70)
    print("Starting high-performance FastAPI server...")
    print("Open your browser and navigate to: http://localhost:8000")
    print("=" * 70)
    uvicorn.run("backend.app:app", host="0.0.0.0", port=8000, reload=False)
