#!/bin/bash

# GitHub Push Helper Script
# Usage: ./push_to_github.sh YOUR_USERNAME REPO_NAME

set -e  # Exit on error

echo "=========================================="
echo "GitHub Push Helper"
echo "=========================================="
echo ""

# Check if username and repo name are provided
if [ $# -lt 2 ]; then
    echo "Usage: ./push_to_github.sh YOUR_USERNAME REPO_NAME"
    echo ""
    echo "Example:"
    echo "  ./push_to_github.sh myusername factorial-calculator-mcp-toolkit"
    echo ""
    exit 1
fi

USERNAME=$1
REPO_NAME=$2

echo "GitHub Username: $USERNAME"
echo "Repository Name: $REPO_NAME"
echo ""

# Check if git is initialized
if [ ! -d .git ]; then
    echo "Error: Not a git repository. Run 'git init' first."
    exit 1
fi

# Check if there are commits
if ! git rev-parse HEAD >/dev/null 2>&1; then
    echo "Error: No commits found. Create an initial commit first."
    exit 1
fi

# Check if remote already exists
if git remote get-url origin >/dev/null 2>&1; then
    echo "Remote 'origin' already exists:"
    git remote get-url origin
    echo ""
    read -p "Do you want to update it? (y/N): " update_remote
    if [[ $update_remote =~ ^[Yy]$ ]]; then
        git remote set-url origin "https://github.com/$USERNAME/$REPO_NAME.git"
        echo "Remote updated!"
    fi
else
    # Add remote
    echo "Adding remote repository..."
    git remote add origin "https://github.com/$USERNAME/$REPO_NAME.git"
    echo "Remote added!"
fi

echo ""
echo "Repository URL: https://github.com/$USERNAME/$REPO_NAME"
echo ""

# Ensure we're on main branch
echo "Ensuring main branch..."
git branch -M main

# Push to GitHub
echo ""
echo "Pushing to GitHub..."
echo ""

if git push -u origin main; then
    echo ""
    echo "=========================================="
    echo "✅ Successfully pushed to GitHub!"
    echo "=========================================="
    echo ""
    echo "Your repository is now available at:"
    echo "https://github.com/$USERNAME/$REPO_NAME"
    echo ""
    echo "Next steps:"
    echo "1. Visit your repository on GitHub"
    echo "2. Add topics: mcp, watsonx-orchestrate, python, fastmcp"
    echo "3. Enable GitHub Actions (optional)"
    echo "4. Share your repository!"
else
    echo ""
    echo "=========================================="
    echo "❌ Push failed"
    echo "=========================================="
    echo ""
    echo "Common issues:"
    echo ""
    echo "1. Repository doesn't exist on GitHub"
    echo "   → Create it first at: https://github.com/new"
    echo ""
    echo "2. Authentication failed"
    echo "   → Use a Personal Access Token instead of password"
    echo "   → Or set up SSH keys: https://github.com/settings/keys"
    echo ""
    echo "3. Permission denied"
    echo "   → Make sure you have write access to the repository"
    echo ""
    echo "For detailed help, see GITHUB_SETUP.md"
    exit 1
fi

# Made with Bob
