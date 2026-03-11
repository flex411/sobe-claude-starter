#!/usr/bin/env bash
# SOBE Claude Code Starter — One-time setup
# Run this after cloning to install recommended plugins.

set -euo pipefail

echo "=== SOBE Claude Code Starter Setup ==="
echo ""

# Check Claude Code is installed
if ! command -v claude &> /dev/null; then
    echo "ERROR: Claude Code CLI not found."
    echo "Install it first: npm install -g @anthropic-ai/claude-code"
    exit 1
fi

echo "Claude Code version: $(claude --version)"
echo ""

# Install recommended plugins
echo "Installing recommended plugins..."
echo ""

PLUGINS=(
    "superpowers"
    "frontend-design"
    "ralph-loop"
)

for plugin in "${PLUGINS[@]}"; do
    echo "  Installing ${plugin}..."
    claude plugin install "${plugin}" 2>/dev/null || echo "  (${plugin} may already be installed or unavailable)"
done

echo ""
echo "=== Setup Complete ==="
echo ""
echo "Next steps:"
echo "  1. Copy sample-app/.env.example to sample-app/.env and fill in values"
echo "  2. cd sample-app && docker-compose up -d"
echo "  3. Open Claude Code in this directory and start building!"
echo ""
echo "Available skills (invoke by describing what you need):"
echo "  - sobe-standards  : Run SOBE engineering standards check"
echo "  - deploy-check    : Pre-deployment verification"
echo "  - new-endpoint    : Guided API endpoint creation"
echo "  - scaffold-project: Scaffold a new project from scratch"
echo ""
echo "Installed plugins provide additional capabilities:"
echo "  - superpowers     : Planning, debugging, code review, TDD workflows"
echo "  - frontend-design : Production-grade UI generation"
echo "  - ralph-loop      : Recurring task scheduling"
