#!/bin/bash

# gAztec Installer
# This script installs and runs gAztec RPC Checker

echo "🚀 Installing gAztec RPC Checker..."

# Update system and install dependencies
sudo apt-get update -y
sudo apt-get install -y curl python3 python3-pip git

# Clone the repo (if not already)
if [ ! -d "$HOME/gAztec-RPC-Checker" ]; then
    git clone https://github.com/haseebbhat1/gAztec-RPC-Checker.git ~/gAztec-RPC-Checker
fi

cd ~/gAztec-RPC-Checker

# Run the script
echo "✅ Running gAztec RPC Checker..."
python3 gAztec.py
