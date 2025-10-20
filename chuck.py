#!/usr/bin/env python3
"""
Simple launcher script for Chuck Norris CLI Game.
Usage: python3 chuck.py [command] [options]
"""
import sys
import os

# Add the current directory to the path so we can import src
sys.path.insert(0, os.path.dirname(__file__))

# Import and run the main function from src package
from src.main import main

if __name__ == "__main__":
    main()