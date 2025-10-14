#!/bin/bash
# Script to push this project to GitHub

echo "=========================================="
echo "Pushing to GitHub Repository"
echo "=========================================="
echo ""

# Check if we're in the right directory
if [ ! -f "image_review_tool.py" ]; then
    echo "Error: Please run this script from the project directory"
    exit 1
fi

# Add all files
echo "Adding files to git..."
git add .

# Create commit
echo ""
echo "Creating commit..."
git commit -m "Initial commit: Interactive Image Review & Approval Tool

Features:
- GUI-based image review with side-by-side comparison
- Three approval options: Approve, Use Original, Needs Work
- Easy option switching before submission
- Notes system for flagged images
- Keyboard shortcuts for efficient workflow
- Auto-save progress and resume capability
- Batch re-enhancement based on review notes
- HTML report generation

Built for GlenenAI Kiosk project to quality-control 2,123+ product images."

# Add remote (update if needed)
echo ""
echo "Adding GitHub remote..."
git remote remove origin 2>/dev/null  # Remove if exists
git remote add origin https://github.com/Karthikeyavvsr/Interactive_GUI_ImageShortlist.git

# Set default branch
echo ""
echo "Setting up main branch..."
git branch -M main

# Push to GitHub
echo ""
echo "Pushing to GitHub..."
git push -u origin main

echo ""
echo "=========================================="
echo "Successfully pushed to GitHub!"
echo "=========================================="
echo ""
echo "Repository: https://github.com/Karthikeyavvsr/Interactive_GUI_ImageShortlist"
echo ""
echo "Next steps:"
echo "1. Visit the repository on GitHub"
echo "2. Add a description and topics"
echo "3. Consider adding screenshots to README"
echo ""
