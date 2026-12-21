<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/10-lan-discovery, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 10 — LAN Discovery (Finding a Host)

**Objective:** Discover available game hosts on the same local network without requiring users to type an address.

### Learn first

- [PacketPeerUDP](https://docs.godotengine.org/en/4.8/classes/class_packetpeerudp.html), [Android export](https://docs.godotengine.org/en/4.8/tutorials/export/exporting_for_android.html), and [multiplayer](https://docs.godotengine.org/en/4.8/tutorials/networking/high_level_multiplayer.html).


### Math lessons

- [High School Statistics](https://www.khanacademy.org/math/probability), Unit 6 Probability: independent events and interpreting repeated trials.
- [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): beacon intervals and timeout durations.

### Math checkpoints

- [ ] **[P10-1] Beacon timeout:** A host broadcasts one beacon every `0.5 s`. If the client expires a session after `3` missed beacon intervals, after how many seconds without a beacon should it mark the session stale?
- [ ] **[P10-2] Consecutive loss:** Assume packet losses are independent and each beacon has a `10%` chance of being lost. What is the probability that three consecutive beacons are all lost? Express it as a percentage.

### Tasks

- [ ] Have the host periodically send a small UDP beacon containing a game identifier, protocol version, session identifier, display name, port, and current player count.
- [ ] Enable broadcast before sending to an IPv4 broadcast address, or evaluate multicast where the target networks support it.
- [ ] Listen for beacons and build a list of discovered sessions.
- [ ] Expire stale entries when a host stops sending beacons.
- [ ] Connect to a selected session using `ENetMultiplayerPeer`.
- [ ] Add manual IP entry as a fallback for networks that block broadcast or device-to-device traffic.
- [ ] Test on a home router, a phone hotspot, and a network with client isolation if available.
- [ ] Document Android export permissions and test discovery on real devices. Godot's networking documentation calls out the Android `INTERNET` permission; some Android devices may also require `CHANGE_WIFI_MULTICAST_STATE` for multicast/broadcast behavior.

### Exit criteria

- [ ] The client lists active compatible sessions and removes stale sessions.
- [ ] A selected session connects to the correct host.
- [ ] Manual IP connection still works when discovery is blocked.
- [ ] The project documents firewall, guest-Wi-Fi, and router isolation limitations.

**Key concepts:** `PacketPeerUDP`, broadcast/multicast, local network addressing, discovery beacons, session compatibility, Android export configuration.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P10-1:** `3 missed intervals × 0.5 s = 1.5 s` without a beacon before marking it stale, assuming the timeout starts at the last successfully received beacon.
- **P10-2:** `0.10 × 0.10 × 0.10 = 0.001 = 0.1%`. This uses the stated independence assumption; real network losses can be correlated, so the model is an exercise rather than a guarantee about Wi-Fi.

</details>

---

**Project navigation**

[← Previous](project-9.md) · [Home](../README.md) · [Next →](project-11.md)
