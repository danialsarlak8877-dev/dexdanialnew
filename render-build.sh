#!/usr/bin/env bash
set -e

echo "🚀 Updating pip..."
pip install --upgrade pip

echo "📦 Force installing correct python-telegram-bot version..."
pip install --force-reinstall --no-cache-dir python-telegram-bot==20.7

echo "📦 Installing dependencies..."
pip install -r requirements.txt
