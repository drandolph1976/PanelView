# PanelView Combined • ELECROW 10.1-inch 1024 × 600

See [Doorbell setup](DOORBELLS.md) for full-screen ring alerts, camera selection, Protect rules and compatibility.
Experimental ESP-IDF 5.5.7 firmware for the early ESP32-P4, 16 MB flash, PSRAM, ESP-Hosted C6, EK79007 display and GT911 touch. It uses the uploaded PanelView board configuration. Confirm the hardware revision before installing. The merged firmware compiled and passed host checks. Physical display operation, network performance and alarm operation remain unverified.

## Installing PV-P4-OTA-3

If Settings shows PV-P4-OTA-1, use the browser to select PanelView-P4-v3.ota.bin. The running v1 firmware still requires one tap on Allow update on the touchscreen before installing. The new release removes that button. If v2 or later is installed, use the web instructions below. Do not use the USB installer for routine updates.

## One-time USB upgrade from pre-OTA combined firmware

This release changes the partition table for two app slots. The previous firmware cannot upload a BIN over Wi-Fi. Use the complete extracted ZIP for this upgrade. Connect the P4 UART USB-C port, leave the C6 alone, and close serial monitors. Do not erase flash or install a merged factory image. Confirm this is the 16 MB early ESP32-P4 version.

Back up the P4 first. Keep the backup private because it contains credentials. These examples use Python with esptool 4.14 and pyserial. Replace COM5 with the UART port.

    python -m esptool --chip esp32p4 --port COM5 read_flash 0x0 0x1000000 backup.bin

On Windows run PanelView.cmd and follow the prompts. Alternatively, in the extracted firmware directory run

    python -m esptool --chip esp32p4 --port COM5 write_flash "@flash_args"

The four separate images update the bootloader, partition table, first app slot and OTA metadata. The old PanelView NVS settings at 0x9000–0xEFFF stay in place. After the restart, check cameras, Wi-Fi, sensors, PIN and one physical doorbell before relying on the display. The supplied installer is for the migration. Do not use it to downgrade a working OTA installation.

## Later updates over Wi-Fi

1. Save outstanding edits and wait for the panel to restart. Open Settings and sign in at the panel's HTTPS address with the displayed code.
2. In Firmware update select a newer trusted PanelView .ota.bin for this model. The separate app BIN included with this release is the same version as the installer. You do not need to install it a second time.
3. In v2 and later, enter the current alarm PIN in the Backup and restore section if one is configured. Click Install firmware and confirm in the browser. Keep power connected and stay on the network. The normal web access code is still required to sign in. Keep the panel on a private network and verify its HTTPS fingerprint. Anyone with web access and the alarm PIN, if configured, can install trusted or untrusted code.
4. The panel writes to the inactive slot and checks image format, project, hardware target, version prefix, size and integrity before selecting it. The firmware is not publisher-signed. Only install a trusted image. Bootloader rollback is enabled for an unconfirmed boot. A failed device may still need a power cycle or USB recovery.
5. Reopen the panel address after restart, sign in with the new code and check Installed firmware. The settings and camera partitions are separate from both firmware slots. Future changes to the partition layout or bootloader would require USB.

## Backup and restore

1. Save changes and reconnect. Under Backup and restore enter the panel’s current alarm PIN if it has one. Enter any nonempty password twice and click Download backup to encrypt the .pvbackup file. Use a long unique password and keep it separately. There is no reset. Encrypted backups require an HTTPS browser with Web Crypto support. To save without encryption, leave both boxes empty and confirm the warning. Anyone with that file can read all credentials and change the contents. Store it securely and restore only trusted files.
2. For encrypted files, the browser uses PBKDF2-SHA256 with 600,000 iterations, a fresh salt and AES-256-GCM. The panel sends saved secrets over the authenticated HTTPS connection to that browser. Only use a trusted device. The file includes the Wi-Fi password, Protect API key, console fingerprint, camera paths and order, doorbell tokens, timers, chime, display preferences, sensor reading selections and alarm PIN verifier. It excludes the device HTTPS private key, temporary access code, live data, firmware and rules stored in Protect.
3. After a clean flash, install v3 or compatible firmware. Connect to the PanelView-Setup hotspot and open https://192.168.4.1, or use Join Wi-Fi and the displayed LAN address. Check the current certificate fingerprint and access code. The fingerprint can change after an erase.
4. Enter the current panel alarm PIN if configured. For encrypted files enter the file password once. Then choose the .pvbackup file and click Restore backup. Check the camera count and network before confirming. The saved Wi-Fi network must be reachable. Wait for the restart and sign in again. A failed Wi-Fi trial reverts to the prior settings. The restored alarm PIN replaces the old one.
5. Keep the panel at its original IP using a DHCP reservation. Restored webhook paths stay the same, but a different IP requires updating the addresses in Protect. Test each doorbell and check your alarm and sensor settings.

## Doorbell chime and camera capacity

In Doorbell alerts choose Classic ding-dong, Crystal bell, Deep brass, Triple knock or Wind chimes. This is the default. In Protect cameras mark each Doorbell, choose Sound for this door and press Preview sound to hear it once. Save to apply. The chosen sound repeats with a roughly one-second pause until timeout or Dismiss. A new door takes priority. Old camera lists and v2 backups use the default until you set overrides. Backups include the individual choices. Use Test chime at a low volume first. Enable the chime and save. A real webhook or Test ring will then play the two-strike sound. Volume is 1–100. Sound defaults to off. This build assumes a speaker on the board audio output with the [10.1-inch I2S pin mapping](https://github.com/nishad2m8/Elecrow-10_1-ESP32-P4/tree/main/01-food-kiosk/peripheral/bsp_audio) (WS 21, BCLK 22, data 23, active-low amplifier 30). Some boards require a separate compatible speaker on the speaker connector.

The web list grows dynamically. One 92 KiB bank holds the active list and another holds a replacement. Each row uses the byte lengths of its name and stream path plus three bytes and 32 more for a doorbell plus one for a sound override. The request limit is 512 KiB. Device memory, browser speed and recorder capacity also matter. Keep stream links backed up. Settings saves restart the panel. The old USB camera provisioning protocol remains limited to 12 and replaces the list, so use web settings to manage cameras.

## Join Wi-Fi on the panel

When no saved network connects, tap **Join Wi-Fi**, select a 2.4 GHz network or enter its name manually, and type the password (8–63 characters). Use Shift for one uppercase letter and #+= for symbols. Tap Join Wi-Fi and wait for the restart. A failed connection restores the previous network settings. If the panel has no cameras or sensors configured, it shows the HTTPS address and access code after joining. Open that address on a phone or computer connected to the same network to finish setup. Leave the Wi-Fi password blank in the browser to keep it.

Once configured, tap Settings → Join Wi-Fi to change networks directly. Back returns to Settings. Joining restarts the panel and keeps the current camera, sensor, PIN and timer preferences.

## One setup page

1. On a configured display tap Settings. To use the alternative setup hotspot, join PanelView-Setup with the temporary password shown, keep the connection despite the lack of internet, and open https://192.168.4.1. On your normal network use the address shown on screen. Verify the displayed SHA-256 prefix against the panel's self-signed certificate and enter the four-digit code.
2. Select cameras, sensors, or both. At least one must stay on. Cameras are the default for existing PanelView installations. Turning off a section keeps its saved entries. Enter the 2.4 GHz Wi-Fi details. The browser can also change Wi-Fi after setup.
3. For cameras add Low H.264 feeds on one recorder. Paste the RTSP 7447 or RTSPS 7441 links. Playback uses plain RTSP 7447. Try 640 × 360 Main or Baseline with short keyframe intervals. H.265 is unsupported.
4. For sensors enter the console IP or hostname and Protect integration API key. The recorder IPv4 is used if the console field is blank. For a self-signed console, use Read certificate and independently verify the full SHA-256 against the console before accepting. Leave it blank for a publicly trusted certificate. The console must be reachable on HTTPS 443 and the panel needs NTP time. Use a least-privilege key. Blank saved passwords, keys and links retain existing values.
5. Check settings validates the form locally. Save settings applies it. Saving with sensors enabled or changing modes, units or Wi-Fi may restart the display. If Wi-Fi association fails during the trial, the prior profile is restored. Reopen Settings if the IP changes.

## Touch controls

Swipe horizontally or use the bottom arrows. Single cameras or groups of four come first, then sensor pages of 12 devices, wrapping in either direction. Auto rotates through the enabled pages. Manual navigation stops rotation. Tap a populated camera tile for single view. Tap the enlarged picture to return to the same group of four.

In web settings, Auto seconds per page sets the rotation delay from 5 to 600 seconds. Manual hold defaults to zero for indefinite manual viewing. Set 1–3600 seconds to advance and resume Auto after inactivity in Manual, including when starting in Manual. Settings and active alarm confirmation pause the timer.

Sensor and error refresh sets the request and retry interval for sensors and sirens from 2 to 600 seconds, initially 5. Failed responses invalidate readings immediately. Missing updates go stale after the interval plus 11 seconds of network allowance. Profile polling stays at five seconds. Slow requests can delay refreshes. Saving changes to these preferences restarts the panel.

Sensors appear alphabetically, followed by sirens. Tap Issues only to filter. Tap a tile to open readings, choose up to three for its summary, or reset with Automatic. Use More readings to page through details. Temperature units are available in web settings and on the sensor page.

Tap the alarm status for Home (or Night) and Away. Choosing Arm or Disarm requires a separate Confirm within 15 seconds. Under Alarm PIN in web settings, check Set, change or remove and enter four digits. Enter this PIN before confirming either action. Five failures block PIN verification for one minute. To remove it, check the same box, supply the current PIN and leave the new PIN blank. Unchecked keeps the existing PIN. No PIN is set initially. With no PIN, anyone at the panel can confirm actions if the API key permits. This local check is separate from the web access code and Protect security. It cannot prevent a physical reset, firmware replacement or direct use of the API key. Use a read-only key to prevent changes. Check actual state in Protect. Polling can miss brief events, and this display is unsuitable as a primary alarm system.

Keep the display on a trusted isolated LAN. RTSP links and video travel in cleartext. Credentials and the device certificate key are kept in unencrypted flash. Protect backups and erase the device before transferring it.

## Development

Build with ESP-IDF 5.5.7 using idf.py build. Increment PROJECT_VER in CMakeLists.txt for releases, preserving the PV-P4-OTA- prefix. Use build/panelview.bin for OTA. Rebuilding does not automatically replace the installer files in firmware. Never merge a factory image to update a configured device.

Run sh tests/run.sh with a C++20 compiler and OpenSSL development headers, python test_setup.py for mock camera protocol tests and python tests/web.py with Playwright and Chromium for mock settings tests. The legacy USB helpers support camera setup only.

The source includes the original PanelView OpenH264 2.6.0 decoder port and ArduinoJson 7.4.2. See vendor/openh264/LICENSE and vendor/ArduinoJson/LICENSE.txt.

Run python tests/backup.py with IDF_PATH set to test the firmware backup conversion. Run python tests/chimes.py preview.wav to render all five effects in order.
