#!/bin/bash

# Factorial Calculator MCP Toolkit Deployment Script
# This script adds the factorial calculator toolkit to watsonx Orchestrate

set -e  # Exit on error

echo "=========================================="
echo "Factorial Calculator Toolkit Deployment"
echo "=========================================="
echo ""

# Get the absolute path to the project directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Project directory: $PROJECT_DIR"
echo ""

# Check if orchestrate CLI is available
if ! command -v orchestrate &> /dev/null; then
    echo "Error: orchestrate CLI not found. Please install ibm-watsonx-orchestrate:"
    echo "  pip install ibm-watsonx-orchestrate"
    exit 1
fi

# Check current environment
echo "Current environment status:"
orchestrate env list
echo ""

# Prompt for environment activation if needed
read -p "Do you want to activate a different environment? (y/N): " activate_env
if [[ $activate_env =~ ^[Yy]$ ]]; then
    read -p "Enter environment name: " env_name
    echo "Activating environment: $env_name"
    orchestrate env activate "$env_name"
    echo ""
fi

# Add the toolkit
echo "Adding factorial-calculator toolkit..."
echo ""

orchestrate toolkits add \
  --kind mcp \
  --name factorial-calculator \
  --description "MCP toolkit with mathematical factorial tools. Provides factorial_value to calculate exact factorial values and factorial_digits to count digits in large factorials." \
  --package-root "$PROJECT_DIR" \
  --command "python src/server.py" \
  --tools "*"

echo ""
echo "=========================================="
echo "Toolkit added successfully!"
echo "=========================================="
echo ""

# Verify the toolkit was added
echo "Verifying toolkit installation..."
orchestrate toolkits list | grep -A 5 "factorial-calculator" || echo "Note: Toolkit may take a moment to appear in the list"
echo ""

echo "Available tools:"
orchestrate tools list | grep -E "(factorial_value|factorial_digits)" || echo "Note: Tools may take a moment to appear in the list"
echo ""

echo "=========================================="
echo "Deployment complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Verify tools are available: orchestrate tools list"
echo "2. Test the tools in watsonx Orchestrate UI"
echo "3. Create agents that use these tools"
echo ""
echo "For more information, see TOOLKIT_DEPLOYMENT_GUIDE.md"

# Made with Bob
