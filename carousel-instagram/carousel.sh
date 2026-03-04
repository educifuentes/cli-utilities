#!/bin/bash

# Instagram Carousel Downloader
# This script downloads images and videos from an Instagram post (carousel).

# Print usage if no argument is provided
if [ -z "$1" ]; then
  echo "Usage: carousel <instagram_url>"
  echo "Example: carousel https://www.instagram.com/p/..."
  exit 1
fi

# Ensure necessary paths are set for dependencies (Homebrew, rbenv, pipx, etc.)
# Homebrew path for Apple Silicon (used for gallery-dl logic)
export PATH="/opt/homebrew/bin:$PATH"

# rbenv setup (for ruby-related dependencies if any)
export PATH="$HOME/.rbenv/bin:$PATH"
eval "$(rbenv init - zsh)"

# pipx managed binaries (where gallery-dl might be installed)
export PATH="$PATH:$HOME/.local/bin"

# Disable oh-my-zsh/zsh update prompts during script execution
export DISABLE_UPDATE_PROMPT="true"
export UPDATE_ZSH_DAYS=30

# Python libexec binaries
export PATH="$(brew --prefix python)/libexec/bin:$PATH"

# Execute the download using gallery-dl
# --cookies-from-browser chrome arguments uses your logged-in Chrome session to authenticate
echo "Downloading Instagram post for URL: $1"
gallery-dl --cookies-from-browser chrome "$@"
