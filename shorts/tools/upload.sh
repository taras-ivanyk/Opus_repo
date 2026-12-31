#!/usr/bin/env bash
# Sends one file to a signed Google Storage link, such as the one in the command that vidIQ `vidiq_video_upload` (localFile) returns.
#   upload.sh FILE 'https://storage.googleapis.com/...'     the link as printed there, with its \\0077, \\0046, \\00452F ...
set -eu
F="$1"; U=$(printf '%b' "$2" | sed 's/\\0077/?/g; s/\\0046/\&/g; s/\\0045/%/g'); U=$(printf '%b' "$U"); T="${3:-video/mp4}"
N=$(wc -c < "$F" | tr -d ' ')
X=$(curl -sS -g -m 40 -o /dev/null -D - -X POST -H 'x-goog-resumable: start' -H "x-upload-content-type: $T" -H "x-upload-content-length: $N" -H 'Content-Length: 0' "$U" | tr -d '\r' | grep -i '^location:' | sed 's/^[^:]*: *//')
[ -n "$X" ] || { echo "the link was refused (it lives one hour)"; exit 1; }
curl -sS -g -m 900 -o /dev/null -w 'HTTP %{http_code}, %{size_upload} bytes in %{time_total} s\n' -X PUT -T "$F" "$X"
