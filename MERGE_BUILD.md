# OClock Merge — Build Record (2026-12-26)

## Deliverable
- `OClock-Merge.apk` — SHA-256 `d0126137847d5e38e439019c4876af359079d349e35a06c532613f018792cfcf`
- Signed with APK Signature Scheme v2 (RSA-2048, `CN=OClock Merge`, project key).
  Verified by independent checker (`merge-tools/verifyv2.py`): digest match + RSA valid.
- Built from the original `OClock زجاج_1.9.100.apk` via apktool 2.4.1 decode → smali merge → v2-sign.
  **Install-verified on the user's device (2026-12-26)**: the plain apktool-rebuilt APK was rejected by the
  device installer ("App not installed") even with no code changes, while the same original bytes re-signed
  with the project key installed fine. Final packaging is therefore **surgical**: every entry of the original
  APK is kept byte-for-byte except `classes3.dex` (which contains all merge code, verified by entry diff),
  then v2-signed. Signing verified structurally and cryptographically (independent checkers agree).
- Note: the decoded manifest work copy dropped `android:enableOnBackInvokedCallback` (apktool 2.4.1
  limitation), but the shipped APK keeps the **original binary manifest** untouched, so the attribute is intact.

## What was merged (from Smart Launcher concepts, rebuilt from scratch in smali — no copied assets)
1. **Backup & restore** (`MergeBackup`): export/import a ZIP (`prefs.json` + `manifest.json` + user files
   under `files/` and `cache/home_glyphs_v7/`) via SAF (`ACTION_CREATE_DOCUMENT`/`OPEN_DOCUMENT`, no new
   permissions). Import shows a confirmation dialog (date, counts), applies prefs with type-tagged JSON,
   restores files atomically, and prunes layout entries whose external AppWidgets are unavailable,
   reporting how many were dropped. Zip-slip/symlink-safe path resolution, entry/size caps.
2. **Daily snapshot** (`MergeBackup.writeDaily` + `MergeDailyWorker`): WorkManager periodic work
   (`oclock_merge_daily`, 1 day, KEEP policy) writes `files/oclock_daily/daily-yyyyMMdd.json` (prefs only),
   keeps last 7. Settings row opens a dialog to restore or delete all snapshots.
3. **Hidden apps** (`MergeHidden`): PIN-gated admin (reuses the app's existing lock PIN via
   `StateStore.load()`), toggle list sorted by label, stored in `hidden_apps` string-set.
   Filtering applied in the app drawer (`HomeAppDrawerView.updateApps`) and Spotlight search
   (`buildSpotlightOverlay$ensureIndex`, cache invalidates via `filterApps` input identity).
4. **Widgets** (catalog 12 → 16 in `HomeWidgetsContent`, drawn in `HomeBuiltinView`):
   - `weather` 4×2 — Open-Meteo (geocoding with `language=ar` + forecast, no API key), manual city
     picker on tap, 1-hour JSON cache per widget, Arabic condition descriptions, hi/lo + weekday.
   - `note` 4×2 — local text per widget id, tap opens a multiline editor dialog.
   - `compass` 2×2 — accelerometer + magnetometer azimuth, cardinal letters (شمال/شرق/جنوب/غرب),
     needle + degrees; sensors registered only while drawn, unregistered on detach, redraws throttled.
   - `digiclock` 4×2 — large HH:mm:ss + Arabic weekday/date line, refreshes every second while visible.
   Widget taps are dispatched in `makeItem$lambda$134` (non-editing long-press path).
5. **Settings integration**: four new rows in the home settings menu (backup, restore, hidden apps,
   daily snapshot) using the native `settingsActionRow` glass style and existing `MenuGlyph`s.
6. **Activity-result routing**: request codes `0x2395/0x2396` handled in `MainActivity.onActivityResult`
   before the existing controller delegation.

## Rebuild (from a decoded copy of the original APK named `base/`)
All generators are deterministic python scripts in `merge-tools/gen/` writing smali into
`base/smali_classes3/com/oclock/liquidglass/` and patching the four host classes.
Order matters: `g4` then `g4b`; `g6` (partial — it stops before P5 on this codebase) then `g6b`;
`g6c` fixes the range-invoke/%register issues from `g6`; `g8` must run on a pristine
`HomeBuiltinView.smali`; `g7` is independent. Then:

```
java -jar apktool_2.4.1.jar b base -o merged-unsigned.apk
python3 merge-tools/sign.py merged-unsigned.apk merged-signed.apk   # needs keys/oclock-merge.p12
python3 merge-tools/verifyv2.py merged-signed.apk
```

Signing key: PKCS12 in the build sandbox (`/tmp/work/keys/oclock-merge.p12`, password in
`merge-tools/sign.py`); regenerate anytime with `merge-tools/makekey.py` (keep the same key for
updates to install over this build).

## Known limitations / follow-ups
- No on-device test was possible in the sandbox; first install should smoke-test: ZIP export→wipe→import,
  daily snapshot restore, hidden apps drawer/Spotlight, weather city pick + first fetch (needs network),
  compass needle direction, note save/reopen.
- Weather/compass freshness assumes the widget remains on the home screen (redraw-on-draw + throttled
  invalidation), consistent with the app's other built-in widgets.
- Security fixes deferred in the approved plan (plain-text PIN storage, update-check hardening) were
  intentionally not part of this build.
