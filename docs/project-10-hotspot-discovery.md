<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 10 — Hotspot Discovery (LAN host discovery)

**Objective:** Discover a game host on the same local network without requiring users to type an IP address.

### Learn first

- Review [Dart UDP sockets](https://api.dart.dev/dart-io/RawDatagramSocket-class.html).
- Before testing on real devices, read the current platform requirements:
  - [Android local network permission](https://developer.android.com/privacy-and-security/local-network-permission)
  - [Apple local network privacy](https://developer.apple.com/documentation/bundleresources/information-property-list/nslocalnetworkusagedescription)
  - [Apple multicast networking entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.networking.multicast)

### Tasks

- [ ] Implement a host beacon containing a protocol version, session identifier, display name, listening port, and expiry/heartbeat information. Avoid including private information.
- [ ] For IPv4 broadcast experiments, enable the socket's broadcast setting before sending. Test subnet-directed broadcast and network-specific behavior; do not assume 255.255.255.255 works on every router, access point, or operating system.
- [ ] Listen for beacons and validate their version, address, port, and freshness before showing a host as available.
- [ ] Expire hosts after a configurable number of missed beacon intervals. One missing beacon must not immediately mark a host offline.
- [ ] Show discovered hosts in a lobby and connect to the selected host. Keep manual IP entry as a diagnostic/fallback option.
- [ ] Test guest Wi-Fi, client isolation, different subnets, VPNs, firewalls, sleep/wake, and changing network interfaces. Some networks intentionally block peer-to-peer traffic and broadcast discovery.
- [ ] Evaluate Bonjour/mDNS as an alternative discovery mechanism for supported platforms. Discovery and game transport are separate concerns.
- [ ] Document platform requirements and test on real hardware. Do not claim that the app can enable or configure the user's Wi-Fi hotspot programmatically.

### Platform notes — re-check before shipping

- **Android:** Android 17 / API level 37 introduces the runtime ACCESS_LOCAL_NETWORK permission for apps targeting API 37 or higher. Apps targeting API 36 or lower currently retain implicit access through INTERNET. Android 16 had an opt-in compatibility path for testing local-network restrictions, but the current Android 17 enforcement guidance marks the earlier opt-in configuration as deprecated. Test the target-SDK 37 permission flow directly and re-check platform behavior at release time.
- **Apple platforms:** Apps using the local network need NSLocalNetworkUsageDescription. IP multicast and broadcast additionally require Apple's multicast networking entitlement; request approval where required. Bonjour service discovery also requires correct service declarations.
- **nearby_connections:** The commonly referenced nearby_connections Flutter plugin is Android-focused; do not present it as a cross-platform fallback for iOS. Evaluate platform support and maintenance before selecting any discovery plugin.

### Project mathematics

#### Learn these topics

- [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): beacon frequency and elapsed time.
- [Statistics essentials — probability](https://www.khanacademy.org/math/probability): independent events and repeated trials.
- [Probability distributions and expected value](https://www.khanacademy.org/math/probability/probability-geometry/expected-value-geo): interpreting likely outcomes without treating them as guarantees.
- Use the shared [mathematics foundations](MATHEMATICS.md) for probability notation and units.

#### Checkpoint exercises

- [ ] **10.1 — Beacon interval:** A host sends one beacon per second. Calculate how many beacon opportunities occur in a 10-second window.
- [ ] **10.2 — Consecutive loss:** If each beacon has a 10% independent chance of being lost, calculate the probability that four consecutive beacons are all lost.
- [ ] **10.3 — Expiry rule:** A client marks a host stale after missing four expected one-second beacons. Approximately how long without a beacon triggers that rule, ignoring scheduling and network jitter?
- [ ] Explain the independence assumption behind multiplying loss probabilities.
- [ ] Explain why a real expiry timer should include tolerance for jitter and device scheduling; one missing beacon must not immediately remove a host.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **10.1:** 10 seconds × 1 beacon/second = **10 beacon opportunities**.
- **10.2:** With independent losses, probability = 0.1 × 0.1 × 0.1 × 0.1 = 0.1⁴ = **0.0001**, which is **0.01%**.
- **10.3:** Four one-second intervals = approximately **4 seconds**. A real timeout should allow additional tolerance for network jitter and device scheduling.

</details>

### Exit criteria

Two devices on a supported LAN can discover and connect to a host. The implementation handles stale beacons and unavailable networks, and platform permissions/entitlements are documented and tested on actual devices.

---


---

**Project navigation**

[← Previous project](project-9-two-player-tag.md) · [Home: roadmap](../README.md) · [Next project →](project-11-mini-shooter-prototype.md)
