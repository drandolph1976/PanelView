# Doorbell setup

PanelView accepts one private ring URL per marked camera, with feeds from one recorder and capacity based on storage. A ring opens the assigned live stream over the existing view. You can use cameras without enabling the sensor module.

## Before you start

Use the ZIP installer to update the existing combined firmware while preserving compatible settings. Back up first. Reserve the panel's IP address in DHCP so webhook URLs keep working. Use the panel's normal LAN address, never its setup hotspot address.

G4 and G6 compatibility depends on the available features. The doorbell or its controller must provide a button-press event that can send a local HTTP webhook, and the selected camera must have a playable H.264 RTSP feed. There is no model whitelist. Check the specific controller and firmware, particularly for devices managed through UniFi Access. If a doorbell has no usable stream, you can select a nearby compatible camera to appear when that door rings. H.265-only feeds cannot play. Video is limited to the existing software decoder, up to 1920 × 1088. Use Low H.264 and short keyframe intervals when possible.

## Set up each door

1. Tap Settings and open the displayed HTTPS address on a phone or computer. Enter the panel access code.
2. Enable cameras. Under Protect cameras, add each camera's name and Low stream link if needed. Check Doorbell on every camera that should open on a ring.
3. Set the shared full-screen duration under Doorbell alerts. The default is 30 seconds and the range is 5–600 seconds. Save and allow the panel to restart.
4. Reopen settings. Confirm the listener is running. Use Test ring on each saved camera. This tests the panel display and stream. It does not test delivery from the controller.
5. In UniFi Protect Alarm Manager, create a separate alarm for each door. Choose the doorbell ring or button-press trigger, select only that door as the source and enable the desired schedule. Choose the outgoing webhook action. Paste the private URL from that camera's card, including port 8088 and the entire path. Choose POST if offered. GET also works. No specific payload or additional headers are needed. Menu names vary by Protect version.
6. Save the rule and press the physical button. Verify the correct view opens and returns. Repeat with a different door. For example, the front button rule should call only the Front Door URL, and the garage button rule only the Garage URL.

## Sound

Enable the chime under Doorbell alerts, choose the volume and save. Test chime previews the selected volume even if the setting is disabled. For each camera marked Doorbell, use Sound for this door to override the default, then save. Preview sound plays once. Test ring uses that door’s saved selection and repeats with a short pause for the duration of the alert. Tap Dismiss to stop early.

## During a ring

The panel pauses rotation and shows the feed at full display height or width, preserving aspect ratio. Tap Dismiss to return early. The timer runs from the first picture, with a timeout from the ring if video never opens. A repeat ring extends the timer. The most recent door takes priority. Returning preserves the underlying camera, grid, or sensor selection and Auto or Manual mode. Normal alarm confirmation timeouts still apply. Camera startup, network and decoder delays can affect timing.

## Troubleshooting and privacy

If Test ring works but the button does not, check the alarm history, rule source, schedule and webhook delivery. Allow TCP 8088 from the console to the panel on the trusted LAN. Block other sources where practical. Never expose this port to the internet. The separate HTTP endpoint accepts only ring notifications. Its URL is a bearer secret sent in cleartext. Anyone who knows it and can reach the panel can trigger that view. Keep URLs out of screenshots and shared logs.

Use Replace URL and Save to revoke a leaked link, then update its rule. Reordering saved cameras keeps their assigned links. Removing a camera or clearing its Doorbell checkbox and saving revokes its link. Replacing the camera list by legacy USB setup clears mappings. A changed panel IP also requires updating the rules.
