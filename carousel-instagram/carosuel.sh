# Instagram Carousel Downloader
carousel() {
  if [ -z "$1" ]; then
    echo "Usage: carousel https://instagram.com/p/..."
    return 1
  fi

  gallery-dl --cookies-from-browser chrome \
    -d . \
    -o "directory=['{user}', '{date:%Y-%m-%d}']" \
    -o "filename={num:02d}_{filename}.{extension}" \
    "$@"
}
