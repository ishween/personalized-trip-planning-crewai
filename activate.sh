#!/bin/bash
# Activation script for the personalized trip planning environment

echo "Activating virtual environment..."
source venv/bin/activate

echo "Virtual environment activated!"
echo "Python version: $(python --version)"
echo "Pip version: $(pip --version)"

echo ""
echo "To run the trip planning system:"
echo "python mainfile.py"

echo ""
echo "To deactivate the virtual environment, run:"
echo "deactivate"
