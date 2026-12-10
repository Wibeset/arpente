#!/bin/sh
# Captures the five screens of the home page's phone from the iOS app in the simulator, in dark mode
# with the sample walks, and writes them as WebP to assets/screens/<lang>/ (750 px wide).
#
#   scripts/capture-screens.sh            # en and fr (the Spanish pages show the English screens)
#   scripts/capture-screens.sh fr         # one language
#   SCREENS="map:map" scripts/capture-screens.sh   # only some screens
#
# Needs Xcode, ../arpente-ios and cwebp (brew install webp).
set -eu

SITE=$(cd "$(dirname "$0")/.." && pwd)
IOS=${IOS_REPO:-$SITE/../arpente-ios}
# A simulator name or UDID; a UDID keeps the capture off a simulator you're using.
DEVICE=${DEVICE:-iPhone 18 Pro Max}
UDID_PATTERN='[0-9A-F]{8}(-[0-9A-F]{4}){3}-[0-9A-F]{12}'
if echo "$DEVICE" | grep -qxE "$UDID_PATTERN"; then
  UDID=$DEVICE
else
  # "Name (" so « iPhone 18 Pro » doesn't pick « iPhone 18 Pro Max ».
  UDID=$(xcrun simctl list devices available | grep -F "    $DEVICE (" | grep -m1 -oE "$UDID_PATTERN")
fi
BUNDLE=ca.wibeset.Arpente
LANGS=${*:-en fr}
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# Site name → app -debugScreen ("" is the home screen the app opens on), plus extra launch arguments.
SCREENS=${SCREENS:-"record:recording stats:progression home: detail:detail map:map"}

xcodebuild -project "$IOS/Arpente.xcodeproj" -scheme Arpente -configuration Debug \
  -destination "platform=iOS Simulator,id=$UDID" -derivedDataPath "$IOS/build" build -quiet CODE_SIGNING_ALLOWED=NO
# A fresh boot: a location alert left on screen by an earlier run would stay over every capture.
xcrun simctl shutdown "$UDID" 2>/dev/null || true
xcrun simctl boot "$UDID"
xcrun simctl bootstatus "$UDID" >/dev/null
xcrun simctl status_bar "$UDID" override --time 9:41 --dataNetwork wifi --wifiMode active \
  --wifiBars 3 --cellularMode active --cellularBars 4 --batteryState discharging --batteryLevel 100
trap 'xcrun simctl status_bar "$UDID" clear; xcrun simctl location "$UDID" clear >/dev/null 2>&1; rm -rf "$TMP"' EXIT

for LANG_CODE in $LANGS; do
  case "$LANG_CODE" in
    fr) LOCALE=fr_CA ;;
    en) LOCALE=en_CA ;;
    *) echo "unknown language: $LANG_CODE (the app is in English and French)" >&2; exit 1 ;;
  esac
  OUT=$SITE/assets/screens/$LANG_CODE
  mkdir -p "$OUT"
  for pair in $SCREENS; do
    name=${pair%%:*} screen=${pair#*:}
    extra=$(case "$name" in (detail) echo -detailShowsRoute ;; (stats) echo -statsPeriod month ;; esac)
    # A clean container for each screen: the recording screen leaves a walk in progress that the
    # app would resume. Location is granted before the first launch, so its alert never shows.
    xcrun simctl uninstall "$UDID" "$BUNDLE" 2>/dev/null || true
    xcrun simctl install "$UDID" "$IOS/build/Build/Products/Debug-iphonesimulator/Arpente.app"
    xcrun simctl privacy "$UDID" grant location-always "$BUNDLE"
    wait=${WAIT:-12}
    if [ "$name" = record ]; then
      # A walk at a walking pace on Mont Royal, from the Kondiaronk belvedere along chemin Olmsted.
      xcrun simctl location "$UDID" start --speed=1.4 --interval=1 \
        45.5034,-73.5873 45.5040,-73.5855 45.5052,-73.5845 45.5062,-73.5838 45.5075,-73.5832 >/dev/null
      wait=${RECORD_WAIT:-160}
    else
      xcrun simctl location "$UDID" set 45.5034,-73.5873 >/dev/null
    fi
    # shellcheck disable=SC2086
    xcrun simctl launch "$UDID" "$BUNDLE" -seedSampleData -inMemoryStore -hasCompletedOnboarding YES -appearance dark \
      -AppleLanguages "($LANG_CODE)" -AppleLocale "$LOCALE" ${screen:+-debugScreen "$screen"} $extra >/dev/null
    # Maps need a few seconds to draw their tiles.
    sleep "$wait"
    xcrun simctl io "$UDID" screenshot "$TMP/raw.png" >/dev/null 2>&1
    # 750 px wide covers the phone frame at 2x.
    sips -s format png --resampleWidth 750 "$TMP/raw.png" --out "$TMP/shot.png" >/dev/null
    cwebp -quiet -q 80 -m 6 -sharp_yuv "$TMP/shot.png" -o "$OUT/$name.webp"
    echo "$OUT/$name.webp"
  done
done
xcrun simctl terminate "$UDID" "$BUNDLE" 2>/dev/null || true
xcrun simctl location "$UDID" clear >/dev/null 2>&1 || true
