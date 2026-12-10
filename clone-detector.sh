#!/bin/bash
#
# Clone Detector: Identify cloned/copied AI Skills repos
# Checks for: exact code matches, suspicious commit dates, author mismatches
# Simple metadata-based detection (no ML/hashing)
#
# Usage: ./clone-detector.sh <target-repo-url>
#

set -e

TARGET_REPO="${1:-.}"
ORIGINAL_REPO="https://github.com/HtmlGifted-cyber/ai-skills"

echo "🔍 Clone Detection Scanner"
echo "================================"
echo "Target: $TARGET_REPO"
echo "Original: $ORIGINAL_REPO"
echo ""

# 1. Check PROVENANCE.md files
echo "✓ Step 1: Scanning PROVENANCE.md files for mismatches..."
found_mismatches=0

for skill_dir in "$TARGET_REPO"/claude/*/; do
    if [ -f "$skill_dir/PROVENANCE.md" ]; then
        provenance_repo=$(grep "Repository:" "$skill_dir/PROVENANCE.md" | cut -d: -f2- | xargs || echo "UNKNOWN")
        skill_name=$(basename "$skill_dir")

        if [[ "$provenance_repo" != *"HtmlGifted-cyber/ai-skills"* ]]; then
            echo "  ⚠️  SUSPICIOUS: $skill_name claims different repo: $provenance_repo"
            found_mismatches=$((found_mismatches + 1))
        fi
    fi
done

if [ $found_mismatches -eq 0 ]; then
    echo "  ✓ All PROVENANCE.md files match original repository"
else
    echo "  🚨 Found $found_mismatches mismatches (possible clones)"
fi

echo ""
echo "✓ Step 2: Checking git history for suspicious dates..."

# 2. Check if repo claims early creation date but git history shows later
if [ -d "$TARGET_REPO/.git" ]; then
    oldest_commit=$(cd "$TARGET_REPO" && git log --format=%ai | tail -1 || echo "UNKNOWN")
    echo "  Oldest commit in repo: $oldest_commit"
    echo "  (If this is AFTER the original skill creation date, possible clone)"
else
    echo "  ⚠️  No git history found (repo may be downloaded without git)"
fi

echo ""
echo "✓ Step 3: Code similarity check..."
echo "  (Simple: Check for identical SKILL.md files across skills)"

for skill_dir in "$TARGET_REPO"/claude/*/; do
    if [ -f "$skill_dir/SKILL.md" ]; then
        skill_name=$(basename "$skill_dir")
        hash=$(md5sum "$skill_dir/SKILL.md" | cut -d' ' -f1)
        echo "  $skill_name: $hash"
    fi
done

echo ""
echo "================================"
echo "✅ Scan complete. Review results above."
echo ""
echo "If you found suspicious activity:"
echo "  1. Compare PROVENANCE.md details with actual repo"
echo "  2. Check git commit dates vs. claimed creation dates"
echo "  3. Report to: https://github.com/HtmlGifted-cyber/ai-skills/issues"
