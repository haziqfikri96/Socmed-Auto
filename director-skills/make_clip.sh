#!/usr/bin/env bash
# Renders the caption-free hero footage for the payoff: gum-myth 3.4–10.6 s at full quality with its HUD
# (banner, badges, captions) hidden, into assets/gum-clip.mp4 (gitignored; re-run this to rebuild it).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; SRC="$HERE/../gum-myth"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
cp -a "$SRC/." "$TMP/"; rm -f "$TMP"/review*.mp4
sed -i 's#</style>#  \#hud { display: none !important; }\n    </style>#' "$TMP/index.html"
cd "$TMP" && npx --yes hyperframes@0.9.30 render --quality high --fps 30 --workers 3 --quiet --start 3.4 --end 10.6 --output "$HERE/assets/gum-clip.mp4"
