#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

echo "Starting Image Scraper CLI setup..."

# 1. Install Dependencies
echo "Step 1: Installing dependencies..."
pip3 install requests beautifulsoup4

# 2. Make the Script Executable
echo "Step 2: Making the Python script executable..."
chmod +x download_images.py

# 3. Setup in ~/bin (Alternative method without sudo)
echo "Step 3: Setting up the 'get-images' command in ~/bin..."
mkdir -p ~/bin
cp download_images.py ~/bin/get-images

# 4. Update PATH in ~/.zshrc
echo "Step 4: Ensuring ~/bin is in your PATH..."
if ! grep -q 'export PATH="$HOME/bin:$PATH"' ~/.zshrc; then
    echo 'export PATH="$HOME/bin:$PATH"' >> ~/.zshrc
    echo "Added ~/bin to PATH in ~/.zshrc."
    echo "Setup complete! Please run 'source ~/.zshrc' or restart your terminal to apply changes, then you can use 'get-images'."
else
    echo "~/bin is already configured in ~/.zshrc."
    echo "Setup complete! You can now use the 'get-images' command."
fi
