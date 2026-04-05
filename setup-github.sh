#!/bin/bash
# setup-github.sh
# Run this script to initialize your local repo and push to GitHub
# Replace GITHUB_USERNAME with your actual GitHub username

REPO_NAME="pm-ai-prospecting-skill"
GITHUB_USERNAME="your-github-username"

echo "🚀 Setting up GitHub repository: $REPO_NAME"
echo ""

# Initialize git
git init
git add .
git commit -m "Initial commit: PM AI Prospecting Skill v2.0

Built a production-grade GTM prospect intelligence skill using Claude AI:
- 1,078 verified contacts across 1,118 U.S. utility companies
- Enterprise (32/32, 100%) + Mid Market (144/144, 100%) complete
- Multi-source research pipeline: ZoomInfo + public records + web research
- Systematic QA audit: caught and removed cross-company contamination
- Branded Excel output with deduplication and source attribution
- Full documentation: SKILL.md, QA rules, research sources guide
"

# Set up remote (uncomment and run after creating repo on GitHub)
# git remote add origin https://github.com/$GITHUB_USERNAME/$REPO_NAME.git
# git branch -M main
# git push -u origin main

echo ""
echo "✅ Local repo initialized."
echo ""
echo "Next steps:"
echo "1. Go to https://github.com/new"
echo "2. Create repo named: $REPO_NAME"
echo "3. Run:"
echo "   git remote add origin https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
echo "   git branch -M main"
echo "   git push -u origin main"
