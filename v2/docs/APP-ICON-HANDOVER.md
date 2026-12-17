# UAP Intelligence — App Icon Handover

## Brand direction
- Visual system: deep navy / black space background with cyan and teal highlights, matching the V2 evidence archive.
- Primary mark: a stylised unidentified aerial object above an Earth horizon, framed by restrained radar rings and a scan beam.
- No lettering inside the launcher mark so it remains legible at small Android launcher sizes.

## Source assets
- `v2/assets/brand/app-icon.svg`: scalable square master icon.
- `v2/assets/brand/app-icon-maskable.svg`: maskable-safe variant for supported PWA launchers.
- Both are original vector brand artwork. They are not documentary evidence and must never be presented as a real UAP photograph or video.

## Web app
The V2 web manifest references the SVG icons. The site header wordmark remains the existing UAP Intelligence identity.

## Android packaging
When creating the Capacitor / native Android project, export the master SVG to the Android launcher asset set:
- Play Store listing icon: 512 × 512 PNG.
- Legacy launcher densities: mipmap-mdpi 48, hdpi 72, xhdpi 96, xxhdpi 144, xxxhdpi 192.
- Adaptive icon foreground and background, with the foreground kept inside the Android adaptive-icon safe zone.
- Round icon variant if required by the selected Android packaging tool.

Before Play Store submission, inspect the exported PNGs on a real Android launcher and verify that device masks do not clip the saucer or Earth horizon.
