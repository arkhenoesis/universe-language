#!/bin/bash
# check_private.sh PATTERN_FILE   stops if a private word is in lines/snow (patterns are kept outside the repository)
cd "$(dirname "$0")/.." || exit 2
if git ls-files . | grep "\.local\."; then echo "PRIVATE: a .local. file is in git"; exit 1; fi
if grep -rInE "/home/|/Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.(com|org|net|edu|gov|io|eu|pt|de|uk|fr|es|ch|nl|it|ai|dev)([^A-Za-z(]|$)" . --exclude=check_private.sh --exclude="*.local.md"; then echo "PRIVATE: path or address"; exit 1; fi
if [ -n "$1" ] && grep -rIniE -f "$1" . --exclude=check_private.sh --exclude="*.local.md"; then echo "PRIVATE: word"; exit 1; fi
echo "nothing private found"
