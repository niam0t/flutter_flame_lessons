# Technical baseline and current references

**Last reviewed:** 2026-12-22

This page records the technical assumptions used by the learning roadmap. It is a dated snapshot, not a promise that package versions or mobile platform policies will remain unchanged. Re-check package pages, changelogs, and platform documentation before upgrading dependencies or shipping a build.

## Repository baseline

The root workspace currently declares Dart SDK constraint ^3.13.5. The Flame lesson packages currently use Flame ^1.38.2. CI installs Flutter from the stable channel rather than pinning a specific Flutter release.

- Keep the workspace and package SDK constraints consistent with the Flutter stable release used by CI.
- Before changing SDK constraints, run flutter --version, flutter pub get, the workspace test script, all pre-commit checks, and all web demo builds.
- Do not copy package versions from blog posts or old examples. Resolve the compatible stable versions and commit the updated lockfiles when an implementation dependency actually changes.

## Flame and related packages

| Package/API | Baseline checked 2026-12-22 | Roadmap guidance |
|---|---|---|
| flame | 1.38.2 is the current stable line; 2.0.0-dev.2 is a prerelease | Teach against the stable 1.x API used by this repository. Evaluate Flame 2 only in a separate migration experiment. |
| flame_tiled | 3.1.2 is the current stable line; 4.0.0 development prereleases are available | Add it only for Project 7. Check its SDK and Flame constraints before selecting a version. |
| JoystickComponent | Built into Flame | Do not add a separate flame_joystick dependency for JoystickComponent. |
| TiledComponent.load | Documented flame_tiled map-loading API | Use the current package documentation and match the map tile size and asset path. |

References:

- [Flame on pub.dev](https://pub.dev/packages/flame)
- [Flame versions](https://pub.dev/packages/flame/versions)
- [flame_tiled on pub.dev](https://pub.dev/packages/flame_tiled)
- [flame_tiled versions](https://pub.dev/packages/flame_tiled/versions)
- [Flame official documentation](https://docs.flame-engine.org/latest/)
- [Flame input documentation](https://docs.flame-engine.org/latest/flame/inputs/inputs.html)
- [Flame camera documentation](https://docs.flame-engine.org/latest/flame/camera.html)
- [Flame collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html)
- [flame_tiled usage](https://pub.dev/packages/flame_tiled)

### API and design notes

- Flame's JoystickComponent is a component provided by Flame. The roadmap should teach it without introducing an extra joystick package.
- Camera coordinate conversion must be applied when pointer input is expressed in screen/global coordinates but player positions are in world coordinates.
- Flame component rotation uses radians. Check a sprite's native facing direction before applying the calculated angle.
- Flame collision detection reports overlaps through hitboxes/callbacks; it does not automatically implement the game's physical response. The game must decide how to bounce, stop, damage, or remove objects. Fast movement and large frame deltas can cause tunneling.
- Use Timer/TimerComponent for timed events such as fuse expiry and cooldowns, not as a substitute for modelling projectile position and velocity.
- The current flame_tiled documentation uses TiledComponent.load(...) for loading maps. Avoid copying API snippets from older Flame/Tiled tutorials without checking the installed package version.

## Timing and movement

Use elapsed time in seconds. A speed in pixels per second multiplied by delta time in seconds produces displacement in pixels.

Keep these concepts distinct:

- Render update: called to prepare the next displayed frame; elapsed delta may vary.
- Fixed simulation step: a deliberately chosen constant interval, if the game requires it. It needs an explicit accumulator/step policy; it is not a Flame class named FixedTimeStep.
- Network send interval: how often inputs or state snapshots are sent. It is independent from render refresh and simulation frequency.

Do not make the learning project more complex than necessary. Projects 0–6 can use Flame's ordinary update(delta) flow. Introduce an accumulator only in Project 9/11 when the learner has a clear reason to compare fixed-step simulation with variable frame updates.

## UDP and LAN networking

Project 8 uses Dart's RawDatagramSocket directly to expose datagram concepts.

- RawDatagramSocket.bind creates a UDP socket bound to a local address and port.
- Listen for RawSocketEvent.read and call receive() to dequeue datagrams; the event is a readiness notification, not the datagram itself.
- RawDatagramSocket.send sends a datagram to a destination address and port. A returned byte count does not acknowledge remote delivery.
- RawDatagramSocket does not have a connect() method. Do not confuse it with RawSocket/Socket APIs for stream-oriented TCP connections.
- UDP does not guarantee delivery, ordering, or duplicate suppression. Add protocol versioning, sequence/session identifiers, validation, and timeouts where appropriate.
- Raw UDP via dart:io is for native targets. Flutter Web cannot use RawDatagramSocket; browser builds need a browser-compatible transport such as WebSocket or WebRTC.

Dart references:

- [RawDatagramSocket](https://api.dart.dev/dart-io/RawDatagramSocket-class.html)
- [RawDatagramSocket.bind](https://api.dart.dev/dart-io/RawDatagramSocket/bind.html)
- [RawDatagramSocket.send](https://api.dart.dev/dart-io/RawDatagramSocket/send.html)
- [RawDatagramSocket.receive](https://api.dart.dev/dart-io/RawDatagramSocket/receive.html)
- [RawSocket](https://api.dart.dev/dart-io/RawSocket-class.html)

The roadmap deliberately teaches raw UDP before considering a higher-level transport. The Dart enet package should not be the default dependency for the curriculum: it is an incomplete binding with native/toolchain setup requirements and is not necessary to understand UDP or build the first LAN prototype.

## Mobile local-network requirements

These requirements can change with OS releases, target SDKs, and app capabilities. Re-check the linked platform documentation before release.

### Android

- Android 17 / API level 37 introduces the runtime ACCESS_LOCAL_NETWORK permission for apps targeting API 37 or higher.
- Apps targeting API 36 or lower currently retain implicit local-network access through INTERNET.
- Android 16 had an opt-in compatibility path to test local-network restrictions, but current Android 17 enforcement guidance marks the earlier opt-in configuration as deprecated. Test the target-SDK 37 permission flow directly.
- Do not assume INTERNET, ACCESS_NETWORK_STATE, or CHANGE_WIFI_MULTICAST_STATE alone describes the complete current permission model for all target SDKs.

Official reference: [Android local network permission](https://developer.android.com/privacy-and-security/local-network-permission) and [Android 16 behavior changes](https://developer.android.com/about/versions/16/behavior-changes-16).

### Apple platforms

- Apps that access the local network need NSLocalNetworkUsageDescription in the app's Info.plist.
- IP multicast and broadcast require Apple's com.apple.developer.networking.multicast entitlement; request approval when required.
- Bonjour discovery also requires the relevant NSBonjourServices declarations.
- Permission prompts should be explained to the user, and denial should not leave the lobby in a broken state.

Official references:

- [NSLocalNetworkUsageDescription](https://developer.apple.com/documentation/bundleresources/information-property-list/nslocalnetworkusagedescription)
- [Multicast networking entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.networking.multicast)

The nearby_connections package commonly referenced in Flutter examples is Android-focused. Do not present it as a cross-platform iOS fallback without verifying its current platform support and maintenance.

## Mathematics baseline

The roadmap includes a required mathematics companion, [MATHEMATICS.md](MATHEMATICS.md), and a separate [MATH_ANSWER_KEY.md](MATH_ANSWER_KEY.md). Khan Academy references are chosen by topic rather than requiring completion of whole courses.

The math sequence covers:

- Unit rates and dimensional analysis for delta time, movement speed, fire rate, and network intervals.
- Coordinates, distance, and geometry for camera/world transforms, collision radii, and map bounds.
- Vectors and normalization for movement, aiming, and projectile velocity.
- Trigonometry and radians for rotation and aiming.
- Probability and expected value for random spawns and unreliable beacons.
- Introductory kinematics for the bomb trajectory.
- Weighted averages and interpolation for remote multiplayer snapshots.

The math problems include assumptions and units. Learners should solve the problems before checking the answer key, then compare calculations with the implementation.

## Review checklist for future updates

- [ ] Check the stable and prerelease package versions on pub.dev.
- [ ] Read changelogs before changing the Flame major/minor baseline.
- [ ] Confirm example API names against documentation for the resolved package version.
- [ ] Check Android target SDK permission behavior and Apple entitlements before testing LAN discovery.
- [ ] Re-run dependency resolution, tests, static quality checks, and web demo builds after dependency or code changes.
- [ ] Update this page's reviewed date and explain any changed assumptions.
