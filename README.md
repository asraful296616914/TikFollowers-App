# TikFollowers

Android app for https://tikfollowers.com/free-tiktok-like

The app opens the live page inside an Android WebView (Capacitor), so any change made on the website shows up in the app without building a new APK.

## Download

Latest APK: https://github.com/asraful296616914/TikFollowers-App/releases/latest/download/TikFollowers.apk

(Phone: allow "Install unknown apps" for your browser, open the APK, install.)

## How it is built

- `capacitor.config.json` - app id `com.tikfollowers.app`, name `TikFollowers`, opens the live site URL.
- `.github/workflows/build-apk.yml` - builds and signs the APK and attaches it to a Release.
  Run it from **Actions -> Build APK -> Run workflow**, or push a tag such as `v1.1.0`.

## Signing (optional, recommended)

Without secrets the APK is signed with a temporary key, so a new version cannot install over an old one.
To keep one permanent key, add the GitHub secrets `KEYSTORE_B64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`.
