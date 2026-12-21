<!-- Status: planned. Complete this checklist after Project 11 before calling the capstone release-ready. -->

# Release checklist — polish, testing, and distribution

**Goal:** Turn the prototype into a robust small game and learn the release pipeline.

**Math and measurement lessons**

- [High School Statistics](https://www.khanacademy.org/math/probability), Unit 1 Displaying a single quantitative variable and Unit 2 Analyzing a single quantitative variable: mean, median, spread and comparing distributions.
- Use these ideas to compare repeated frame-time, load-time and network measurements. Do not use a single run as proof of a performance improvement.

## Math checkpoints

- [ ] **[PH5-1] Frame budget:** Calculate the time budget per frame at `60 FPS` and `30 FPS` in milliseconds. Explain why a frame taking longer than the budget can cause a missed frame.
- [ ] **[PH5-2] Mean and median:** Five measured frame times are `15, 16, 16, 17, 36 ms`. Calculate the mean and median. Which better describes a typical frame in this sample, and why?

## Tasks

- [ ] Add sound effects, music, animation transitions, hit feedback, and simple visual effects.
- [ ] Add pause/resume, settings, volume controls, and remappable input actions.
- [ ] Check keyboard/mouse, controller, and touch UX separately.
- [ ] Add persistence only where needed (settings and optional local progression); do not serialize transient network state as save data.
- [ ] Profile scene complexity, physics work, and network traffic on desktop and Android.
- [ ] Add automated tests for pure gameplay rules and a repeatable headless project-load/smoke-test step to CI.
- [ ] Export a desktop build and an Android build; test installation, permissions, input, display scaling, suspend/resume, and network behavior on hardware.
- [ ] Document versioning, export settings, known issues, and release instructions.

## Exit criteria

- [ ] A fresh checkout can be imported, tested, and exported using the documented steps.
- [ ] No known high-severity gameplay, save-data, or multiplayer defects remain.
- [ ] Desktop and Android builds are tested on actual target devices.
- [ ] The release notes describe changes and known limitations.
- [ ] Performance comparisons include repeatable measurements and use appropriate summary statistics.

---

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **PH5-1:** At 60 FPS, frame budget is `1000 / 60 ≈ 16.67 ms`. At 30 FPS it is `1000 / 30 ≈ 33.33 ms`. Work that exceeds the available frame budget delays completion of the frame and can lower the achieved frame rate or cause stutter.
- **PH5-2:** Mean is `(15 + 16 + 16 + 17 + 36) / 5 = 100 / 5 = 20 ms`. Median is `16 ms`. The median better represents a typical frame in this small sample because the 36 ms outlier pulls the mean upward. The outlier should still be investigated.

---

</details>

---

**Project navigation**

[← Previous](project-11.md) · [Home](../README.md)
