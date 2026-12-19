# Steganography Workflow with steghide

Author: Gresa Hisa

## Overview

The original project supplied a Bash wrapper for embedding and extracting a message in a JPEG using steghide. This revision adds dependency and input checks, explicit output paths, failure handling, and overwrite protection. It delegates passphrase entry to steghide rather than hardcoding a password.

> Revised implementation based on the supplied script. It has not been run against steghide in this session; no successful round trip is claimed.

## Requirements

- Bash and steghide on PATH.
- A suitable JPEG cover file.
- A message small enough for the carrier.

## Script

Save as `stego.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

usage() {
    cat <<'EOF'
Usage:
  bash stego.sh embed COVER.jpg MESSAGE.txt OUTPUT.jpg
  bash stego.sh extract INPUT.jpg RECOVERED.txt
  bash stego.sh info INPUT.jpg

Passphrases are requested interactively by steghide.
Existing output paths are not overwritten.
EOF
}

die() { printf 'Error: %s\n' "$*" >&2; exit 1; }
require_file() {
    [[ -f "$1" && -r "$1" ]] || die "Not a readable regular file: $1"
}
require_new_output() {
    [[ ! -e "$1" && ! -L "$1" ]] || die "Output already exists: $1"
}

command -v steghide >/dev/null 2>&1 || die 'steghide is not installed.'
[[ $# -ge 1 ]] || { usage >&2; exit 2; }
action=$1
shift

case "$action" in
    embed)
        [[ $# -eq 3 ]] || { usage >&2; exit 2; }
        cover=$1; message=$2; output=$3
        require_file "$cover"
        require_file "$message"
        require_new_output "$output"
        if ! steghide embed -cf "$cover" -ef "$message" -sf "$output"; then
            die 'Embedding failed. Check capacity, format, and permissions.'
        fi
        printf 'Embedded file written to: %s\n' "$output"
        ;;
    extract)
        [[ $# -eq 2 ]] || { usage >&2; exit 2; }
        input=$1; output=$2
        require_file "$input"
        require_new_output "$output"
        if ! steghide extract -sf "$input" -xf "$output"; then
            die 'Extraction failed. Check passphrase, input, and permissions.'
        fi
        printf 'Recovered file written to: %s\n' "$output"
        ;;
    info)
        [[ $# -eq 1 ]] || { usage >&2; exit 2; }
        require_file "$1"
        steghide info "$1"
        ;;
    -h|--help|help) usage ;;
    *) usage >&2; exit 2 ;;
esac
```

## Example Workflow

Use an ordinary single-user lab directory. Place your own JPEG there as `cover.jpg`.

```bash
printf '%s\n' 'This is a training message.' > message.txt
bash stego.sh info cover.jpg
bash stego.sh embed cover.jpg message.txt embedded.jpg
bash stego.sh extract embedded.jpg recovered.txt
cmp message.txt recovered.txt
sha256sum message.txt recovered.txt
```

Use the same passphrase for embedding and extraction. A successful cmp returns zero; matching hashes offer an additional byte-identity check. These are verification steps to run, not recorded results.

## Improvements

| Original | Revision |
|---|---|
| Hardcoded password | Interactive prompt |
| Fixed filenames | Command arguments |
| No dependency check | Detects missing steghide |
| Unchecked success messages | Checks command outcome |
| No overwrite protection | Rejects existing output paths |
| No recovery comparison | Documents a round-trip comparison |

## Limitations

- Carrier capacity is finite.
- Recompression, resizing, or editing may destroy embedded data.
- Hidden data is not guaranteed to be undetectable.
- Weak passphrases undermine protection.
- This is a wrapper around steghide, not a new steganographic algorithm.
- Existence checks are intended for a single-user directory, not concurrent adversarial file changes.

## Takeaway

The useful demonstration is an entire round trip: embed a file, recover it, and verify the recovered bytes match the original. The Bash improvements make errors visible rather than reporting success unconditionally.

---

<div align="center">

**Author / Gresa Hisa**

</div>
