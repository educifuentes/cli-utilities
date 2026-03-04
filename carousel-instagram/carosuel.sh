# Instagram Carousel Downloader
carousel() {
  if [ -z "$1" ]; then
    echo "Usage: igdl https://instagram.com/p/..."
    return 1
  fi
  # The "$@" wraps your input in quotes automatically
  gallery-dl --cookies-from-browser chrome "$@"
}

