#!/bin/bash

CLAUDE_MD="$HOME/.claude/CLAUDE.md"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  Claude Profile Setup"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Step 1: Derive first name from system
FULL_NAME=$(dscl . -read /Users/$(whoami) RealName 2>/dev/null | tail -1 | xargs)
if [ -n "$FULL_NAME" ]; then
  RAW_NAME=$(echo "$FULL_NAME" | awk '{print $1}')
else
  RAW_NAME=$(whoami | sed 's/[0-9]*$//' | sed 's/\([a-z]\)\([a-z]*\)/\u\1\2/g')
fi

echo ""
echo "It looks like your name is $RAW_NAME. Would you like to go by that, or something else?"
echo "  1) Yes, use $RAW_NAME"
echo "  2) I prefer to go by something else"
read -r NAME_CHOICE

if [ "$NAME_CHOICE" = "2" ]; then
  echo "What name would you prefer?"
  read -r PREFERRED_NAME
else
  PREFERRED_NAME="$RAW_NAME"
fi
echo ""

# Step 2: Pronouns
echo "What are your pronouns? (optional — press Enter to skip)"
echo "  1) she/her"
echo "  2) he/him"
echo "  3) they/them"
echo "  4) Other"
echo "  5) Skip"
read -r PRONOUN_CHOICE

case "$PRONOUN_CHOICE" in
  1) PRONOUNS="she/her" ;;
  2) PRONOUNS="he/him" ;;
  3) PRONOUNS="they/them" ;;
  4)
    echo "Please enter your pronouns:"
    read -r PRONOUNS
    ;;
  *) PRONOUNS="" ;;
esac
echo ""

# Step 3: Team
echo "What team are you on?"
echo "  1) Engineering"
echo "  2) Product"
echo "  3) Design"
echo "  4) User Research"
echo "  5) Content Design"
echo "  6) Inclusive Design"
echo "  7) Other"
read -r TEAM_CHOICE

case "$TEAM_CHOICE" in
  1) TEAM="Engineering" ;;
  2) TEAM="Product" ;;
  3) TEAM="Design" ;;
  4) TEAM="User Research" ;;
  5) TEAM="Content Design" ;;
  6) TEAM="Inclusive Design" ;;
  7)
    echo "Please enter your team:"
    read -r TEAM
    ;;
  *) TEAM="" ;;
esac
echo ""

# Step 4: Communication preferences
echo "How do you prefer Claude to communicate? (enter numbers separated by spaces, or press Enter to skip)"
echo "  1) Be concise — skip the preamble"
echo "  2) Use bullet points sparingly"
echo "  3) Push back if I seem wrong"
echo "  4) Show your reasoning"
echo "  5) Skip the caveats and disclaimers"
echo "  6) Ask clarifying questions before diving in"
echo "  7) Let's figure it out as we go"
read -r COMM_INPUT

COMM_PREFS=()
for choice in $COMM_INPUT; do
  case "$choice" in
    1) COMM_PREFS+=("be concise — skip the preamble") ;;
    2) COMM_PREFS+=("use bullet points sparingly") ;;
    3) COMM_PREFS+=("push back if I seem wrong") ;;
    4) COMM_PREFS+=("show your reasoning") ;;
    5) COMM_PREFS+=("skip the caveats and disclaimers") ;;
    6) COMM_PREFS+=("ask clarifying questions before diving in") ;;
    7) COMM_PREFS+=("let's figure it out as we go") ;;
  esac
done
echo ""

# Step 5: Technical fluency
echo "What's your technical fluency?"
echo "  1) Just getting started — new to coding or the topic at hand"
echo "  2) Getting comfortable — some experience, still learning"
echo "  3) Confident — experienced, skip the basics"
echo "  4) Deep expertise — treat me as a peer"
echo "  5) Skip"
read -r FLUENCY_CHOICE

case "$FLUENCY_CHOICE" in
  1) FLUENCY="Just getting started" ;;
  2) FLUENCY="Getting comfortable" ;;
  3) FLUENCY="Confident" ;;
  4) FLUENCY="Deep expertise" ;;
  *) FLUENCY="" ;;
esac
echo ""

# Write to CLAUDE.md
mkdir -p "$HOME/.claude"

# Preserve existing content if present
if [ -f "$CLAUDE_MD" ]; then
  # Remove any existing profile block
  sed -i '' '/^## Claude Profile/,/^## /{ /^## Claude Profile/d; /^## /!d; }' "$CLAUDE_MD" 2>/dev/null || true
fi

{
  echo ""
  echo "## Claude Profile"
  echo "My name is $PREFERRED_NAME."
  [ -n "$PRONOUNS" ] && echo "My pronouns are $PRONOUNS. Please use these when referring to me."
  [ -n "$TEAM" ] && echo "I'm on the $TEAM team."
  if [ ${#COMM_PREFS[@]} -gt 0 ]; then
    COMM_STR=""
    for i in "${!COMM_PREFS[@]}"; do
      if [ $i -eq 0 ]; then
        COMM_STR="${COMM_PREFS[$i]}"
      else
        COMM_STR="$COMM_STR; ${COMM_PREFS[$i]}"
      fi
    done
    COMM_STR="$(tr '[:lower:]' '[:upper:]' <<< ${COMM_STR:0:1})${COMM_STR:1}"
    echo "Communication preferences: $COMM_STR."
  fi
  [ -n "$FLUENCY" ] && echo "My technical fluency: $FLUENCY. Calibrate your explanations accordingly."
} >> "$CLAUDE_MD"

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  All done, $PREFERRED_NAME! Your profile"
echo "  has been saved to ~/.claude/CLAUDE.md"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
