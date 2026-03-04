# Image Scraper CLI (macOS)

Lo uso para descargar fotos de sitios de fotografía.

Usage:

## Setup Guide for macOS

Follow these steps to make the script executable globally on your system.

### 1. Install Dependencies

Make sure you have `requests` and `beautifulsoup4` installed:

```bash
pip3 install requests beautifulsoup4
```

### 2. Make the Script Executable

Give the file execute permissions:

```bash
chmod +x download_images.py
```

### 3. Move/Symlink to a Global Bin Directory

To run it from anywhere, copy or move it to a directory in your `PATH`. A common choice is `/usr/local/bin` (which may require `sudo`):

```bash
sudo cp download_images.py /usr/local/bin/get-images
```

### 4. Alternative method (Using `~/bin`)

If you don't want to use `sudo`, you can place it in user's `~/bin`:

```bash
mkdir -p ~/bin
cp download_images.py ~/bin/get-images
```

Then, ensure `~/bin` is in your `PATH`. You can do this by adding the following to `~/.zshrc`:

```bash
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

---

## Usage

Once installed globally, you can run `get-images` from any directory.

### Basic Usage (Auto folder name)

The script will automatically create a folder based on the last part of the URL.

```bash
get-images "https://example.com/gallery-url"
```

### Specify an Output Folder Name

Use the `-o` or `--output` argument to specify a custom output folder name in your current directory:

```bash
get-images "https://example.com/gallery-url" -o my_custom_folder
```

### Help Context

You can view the available options by running:

```bash
get-images --help
```
