#!/bin/bash
# Verification script for Gomoku engine installation

set -e

echo "========================================"
echo "Gomoku Engine Installation Verification"
echo "========================================"
echo ""

# Check Python version
echo "1. Checking Python version..."
python3 --version
echo "   ✓ Python available"
echo ""

# Create virtual environment
echo "2. Creating virtual environment..."
python3 -m venv .verify_venv
echo "   ✓ Virtual environment created"
echo ""

# Install package
echo "3. Installing package..."
.verify_venv/bin/pip install -e . > /dev/null 2>&1
echo "   ✓ Package installed"
echo ""

# Test imports
echo "4. Testing imports..."
.verify_venv/bin/python -c "from gomoku import Board, Player, GameEngine, GameState, Move, save_game, load_game, GameModeManager, GameMode, PlayerType" 2>&1
if [ $? -eq 0 ]; then
    echo "   ✓ All imports successful"
else
    echo "   ✗ Import failed"
    exit 1
fi
echo ""

# Run test suite
echo "5. Running test suite..."
.verify_venv/bin/python test_init.py > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "   ✓ All tests passed"
else
    echo "   ✗ Tests failed"
    exit 1
fi
echo ""

# Test CLI initialization
echo "6. Testing CLI initialization..."
echo -e "1\nquit" | timeout 5 .verify_venv/bin/python -m gomoku > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "   ✓ CLI initialized successfully"
else
    echo "   ✗ CLI initialization failed"
    exit 1
fi
echo ""

# Run example usage
echo "7. Running example usage..."
.verify_venv/bin/python example_usage.py > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "   ✓ Example usage successful"
else
    echo "   ✗ Example usage failed"
    exit 1
fi
echo ""

# Cleanup
echo "8. Cleaning up..."
rm -rf .verify_venv
echo "   ✓ Cleanup complete"
echo ""

echo "========================================"
echo "✓ All verification checks passed!"
echo "The Gomoku engine is ready to use."
echo "========================================"
echo ""
echo "Quick start:"
echo "  python3 -m venv .venv"
echo "  source .venv/bin/activate"
echo "  pip install -e ."
echo "  python -m gomoku"
echo ""
