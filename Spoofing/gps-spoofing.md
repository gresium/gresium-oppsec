# GPS and location manipulation — practical tool reference

Primary sources are linked below. Capabilities were researched, not certified by hands-on testing on every OS, phone or receiver.

There are three distinct targets: the application's location input, the operating system's reported location, and the receiver's actual GNSS radio input. Choose tooling for the layer under assessment. A VPN changes network egress and may change IP geolocation; it does not itself change GNSS coordinates.

## Physical phones and application testing

### 1. pymobiledevice3 — scripted location simulation on iOS devices
**Project:** https://github.com/doronz88/pymobiledevice3  
**Recipes:** https://doronz88.github.io/pymobiledevice3/guides/cli-recipes/  
**Access:** Open-source Python tooling; paired physical device.

A substantial omission from basic GPS lists. It exposes Apple device services and developer operations, including location simulation. It is useful when you need an auditable scripted workflow rather than repeatedly operating a commercial map interface.

**Use:** Pair the test phone, enable the developer requirements for its OS, and follow the project's current developer-service/tunnel instructions. Apply a fixed test coordinate, verify it in the application, run the scenario and explicitly stop simulation afterward. Record device and OS builds with the command version.

**Limits:** Developer-service transport and command paths vary by iOS generation. Do not assume an old simulate-location command applies to a current device. This changes a software location input; it is not an RF-level receiver test.

### 2. Xcode — Apple-supported location scenarios
**Docs:** https://developer.apple.com/documentation/xcode/simulating-location-in-tests  
**Access:** macOS, Xcode and a suitable test application/device.

A strong choice when source access or a debug-capable build is available. Static locations and GPX-based journeys allow repeatable tests of geofences, location-dependent UI and background behavior.

**Use:** Create a route that crosses the application's relevant boundary and run it through the location-simulation controls or test configuration. Capture the app's received coordinates and the server's decision. Repeat with denied permission, stale data and interrupted updates.

**Limits:** A simulator result is not a physical-device result. Debug-session behavior may differ from a production build, and simulated location does not reproduce the receiver's satellite tracking, antenna or RF behavior.

### 3. Android mock-location provider — physical-device baseline
**API:** https://developer.android.com/reference/android/location/LocationManager  
**Access:** Android developer options and an installed test provider.

Android's mock-location mechanisms provide a controlled way to feed synthetic locations on a real device. This is often the clearest starting point for determining whether business logic accepts client-supplied coordinates without sufficient corroboration.

**Use:** Select the dedicated provider as the mock-location app, feed known coordinates and inspect what the application actually receives. Include position jumps, poor accuracy, missing updates and realistic route changes. Compare UI results with backend authorization or transaction decisions.

**Limits:** Applications can recognize mock locations. A rejection is a useful result, not evidence that the tool failed. Fused location, device policy and OS versions affect behavior; changing one provider does not guarantee every consumer receives the same value.

### 4. Tenorshare iAnyGo — commercial physical-device interface
**Official guide:** https://www.tenorshare.com/guide/how-to-change-your-location-on-iphone.html  
**Access:** Paid desktop product; device connection and trust/developer setup depend on platform.

A GUI option for single points and route-style location changes. Useful for repeated manual exercises when the operator does not need to maintain a developer-service script.

**Use:** Trial it against the exact phone, OS build and assessed application before buying or scheduling an engagement. Establish a real-location baseline, apply one test point, verify the app's received position and then test a route. Confirm recovery after stopping or disconnecting the tool.

**Limits:** Vendor compatibility statements are not independent certification, and the reviewed product and guide pages had inconsistent version claims. Treat support as a per-device acceptance test. Do not infer that advertised application compatibility means a security control has been bypassed.

## Repeatable virtual-device and browser cases

### 5. Android Emulator — route and boundary regression
**Docs:** https://developer.android.com/studio/run/emulator-extended-controls  
**Access:** Android Studio/SDK on a supported development host.

Extended controls expose location and route simulation. Particularly useful for a matrix of locations and app versions, with snapshots and test automation keeping the setup consistent.

**Use:** Create a baseline virtual device and use Location controls to apply fixed points or imported routes. Repeat the same route after an application fix. Include permission changes and transitions between foreground and background.

**Limits:** Emulation does not reproduce every physical sensor, device-integrity signal or OEM location service. Use it to reproduce business-logic behavior, then confirm findings that depend on physical-device characteristics on actual hardware.

### 6. Genymotion — controllable Android GPS parameters
**Docs:** https://docs.genymotion.com/features/gps/  
**Access:** Commercial Android virtualization; available features depend on edition.

Its GPS controls expose position, altitude, accuracy, speed and bearing. These parameters help assess whether the application relies only on latitude/longitude or also reacts appropriately to uncertainty and movement.

**Use:** Start with a stationary point, vary reported accuracy, then run a movement case with known speed and bearing. Record which values reach the application and which affect its decision. Keep a saved baseline for retesting.

**Limits:** GPS bearing is not the same as gyroscope or accelerometer output. The documentation explicitly distinguishes those sensors. An emulator-detection outcome should be reported separately from location-validation behavior.

### 7. Chrome DevTools Sensors — browser geolocation
**Docs:** https://developer.chrome.com/docs/devtools/sensors/  
**Access:** Chrome; built-in developer tools.

Useful for web applications that consume browser geolocation. Custom coordinates and unavailable-location behavior make quick manual tests possible without changing the host's network routing.

**Use:** Open Sensors, choose a custom location and grant or deny geolocation permission as required by the test. Observe the application request carrying the location and compare the server response. Include a fresh session so cached state does not mask the change.

**Limits:** This overrides browser-exposed location, not IP geolocation or the phone's GNSS receiver. Success may demonstrate excessive trust in browser input, but it does not show that another device or service was relocated.

### 8. Playwright — automated browser geolocation matrix
**Docs:** https://playwright.dev/docs/emulation#geolocation  
**Access:** Open-source browser automation.

Useful for repeatedly testing geography-dependent web decisions across browser contexts. It can combine geolocation settings, permissions, isolated sessions and assertions.

**Use:** Create a fresh context with explicit coordinates and geolocation permission. Visit your staging application and assert the expected backend-visible outcome. Repeat with a second location and with permission denied. Save traces for failed cases.

**Limits:** Browser engine support and permissions differ. Changing context location does not alter egress IP, timezone or account history automatically. Vary those signals independently when the application combines them, so the cause of a result remains clear.

## Receiver-level GNSS equipment

Use a conducted connection or properly isolated RF test enclosure for these systems. Equipment selection depends on signals, bands, channel count, timing requirements and the receiver interface. The following descriptions are procurement and test-planning guidance, not over-the-air transmission recipes.

### 9. Safran Skydel — configurable GNSS simulation engine
**Product:** https://safran-navigation-timing.com/product/skydel-simulation-engine/  
**Access:** Commercial software with supported compute, RF hardware and licensed features.

The relevant category when a test requires controlled GNSS signals rather than a mobile application's coordinates. Its scenario and automation capabilities support reproducible receiver experiments; advanced interference features depend on the configuration and license.

**Use:** Specify the receiver's supported constellations and bands, the trajectory and the measurement criteria before selecting hardware. Establish a nominal scenario and then have the RF test operator introduce the licensed impairment scenario. Correlate receiver output with scenario timestamps.

**Limits:** Software alone is not a complete RF test bench. Different hardware and licenses expose different capabilities. Obtain a demonstrated scenario using the proposed configuration before procurement.

### 10. Safran GSG-8 Gen2 — integrated GNSS test platform
**Product:** https://safran-navigation-timing.com/product/skydel-gsg-8-gen2/  
**Access:** Commercial turnkey hardware powered by Skydel.

Relevant when an integrated and supported simulator is preferable to assembling compatible components. The vendor documents multi-instance simulation and interference testing, including spoofing scenarios.

**Use:** Supply the vendor with the exact receiver, signal requirements and desired resilience cases. Run an acceptance demonstration that includes normal acquisition, the planned abnormal condition and recovery. Request machine-readable scenario and result exports for repeatability.

**Limits:** This is the hardware delivery option for the Skydel ecosystem, not a separate software technique. Do not assume every GSG model includes the same advanced features. Quote the exact options in the test plan rather than only the family name.

### 11. Spirent GSS9000 — high-end multi-GNSS RF simulation
**Vendor reference:** https://www.spirent.com/assets/u/gss9000-series-brochure  
**Access:** Commercial specialist equipment and configured simulation software.

A serious candidate for work where signal fidelity, multiple frequencies and controlled constellation behavior matter. It belongs in receiver engineering and resilience assessments rather than phone-app location testing.

**Use:** Define quantitative pass/fail measures: position error, time error, acquisition/reacquisition behavior and alarm reporting. Request the precise signal and scenario options needed for those measures and reproduce them on the proposed instrument configuration.

**Limits:** A family brochure does not establish that a particular unit supports your desired interference scenario. Confirm the currently supplied model, options and support path with the vendor. Procurement cost and integration effort are substantial relative to application-level tooling.

### 12. Rohde & Schwarz SMBV100B — vector generator with GNSS options
**Product:** https://www.rohde-schwarz.com/product/smbv100b  
**GNSS reference:** https://www.rohde-schwarz.com/ch/produkte/messtechnik/digitale-standards/gnss-simulation_63493-1124871.html  
**Access:** Commercial instrument; GNSS functionality requires the relevant options.

Useful when the lab already uses RF test instrumentation and needs controlled navigation signals or trajectories. The option matrix matters: supported constellations, signal types and scenario features are not determined by the base instrument name alone.

**Use:** Match the receiver's signal requirements to the installed options, then establish a repeatable nominal trajectory. Integrate receiver logs and instrument control into the same test timeline.

**Limits:** Do not describe every GNSS signal generator as a turnkey advanced-spoofing system. Verify the particular scenario against the instrument's option list and vendor demonstration.

### 13. LabSat 4 — real-world GNSS recording and replay
**Product:** https://www.labsat.co.uk/en/products/labsat-4  
**Access:** Commercial hardware; capabilities depend on variant.

Useful when the goal is replaying a captured RF environment consistently across receivers or firmware versions. It can eliminate repeated field trips for a known scenario.

**Use:** Select the recording/replay variant for the required bands and bandwidth. Capture an approved reference environment, retain the recording metadata, and replay it through the isolated receiver test setup. Compare outputs across firmware builds using the same source file.

**Limits:** Replaying a recording is different from freely generating an arbitrary new trajectory or synchronized competing constellation. Additional simulation software and compatible configuration may be needed for synthetic scenarios. Do not count record/replay capability as proof of advanced spoofing capability.

## What to measure

A useful location finding identifies which signal was manipulated, what the application or receiver believed, and which consequential decision changed. For application tests, preserve backend outcomes alongside coordinates. For RF tests, preserve simulator configuration, receiver firmware, timing and recovery behavior.

**Selection:** pymobiledevice3/Xcode for iOS developer-service workflows; an Android mock provider for physical Android; Playwright for web regression; Skydel/GSG-8 or a specified RF instrument for receiver-level work; LabSat for repeatable captured environments.

---

<div align="center">

**Author / Gresa Hisa**

</div>
