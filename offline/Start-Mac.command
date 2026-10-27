#!/bin/sh
cd "$(dirname "$0")" || exit 1
if command -v python3 >/dev/null 2>&1; then
  python3 launch.py
else
  echo "Python 3.10 or newer is required for this portable prototype. See START-HERE.txt."
fi
printf '\nPress Enter to close this window. '
read answer
