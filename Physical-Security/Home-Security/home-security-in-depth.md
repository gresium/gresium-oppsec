# Home Security In Depth — High-Risk Edition

A deep guide to protecting the home of a public figure, from the public records that reveal your address down to the door of the safe room. It expands sections 4–9 of **physical-security.md** and links to **privacy-and-anonymity-tools.md** and **security-checklist-from-zero.md**.

> **Status:** current as of **November 2026**. Standards are mostly European (EN/DIN). UK and US equivalents are noted where they matter. Building, data-protection and camera laws differ by country and canton, so check before you install.
>
> **Scope:** this is defensive only. It doesn't cover weapons, lock bypass or surveillance evasion. Items marked  need a professional: an installer, your police crime-prevention officer or your parliament/police security service.

**Legend:**  do first ·  do soon ·  good practice ·  professional needed

**How to use this guide:** run the **audit in §27** first. Fix what's red using the matching section, set up the **routines in §23**, then print the **fridge card in §29** for the household.

---

## Contents

0. [What Changed 2025-2026](#0-what-changed-2025-2026)
1. [How Attacks on Homes Happen](#1-how-attacks-on-homes-happen)
2. [The Time Budget: Detect, Delay, Respond](#2-the-time-budget-detect-delay-respond)
3. [Rings of Protection](#3-rings-of-protection)
4. [Your Address in Public Records](#4-your-address-in-public-records)
5. [Choosing or Moving to a New Home](#5-choosing-or-moving-to-a-new-home)
6. [Neighbourhood and Approaches](#6-neighbourhood-and-approaches)
7. [Perimeter: Fences, Gates, Planting, Driveway](#7-perimeter-fences-gates-planting-driveway)
8. [The Shell: Doors](#8-the-shell-doors)
9. [The Shell: Windows, Glass and Other Openings](#9-the-shell-windows-glass-and-other-openings)
10. [Locks, Cylinders and Key Systems](#10-locks-cylinders-and-key-systems)
11. [Apartments and Shared Buildings](#11-apartments-and-shared-buildings)
12. [Alarm System Design](#12-alarm-system-design)
13. [Video Surveillance Design](#13-video-surveillance-design)
14. [Lighting](#14-lighting)
15. [Interior Zoning and the Night Zone](#15-interior-zoning-and-the-night-zone)
16. [The Safe Room](#16-the-safe-room)
17. [At the Door: Visitor Protocol and Scripts](#17-at-the-door-visitor-protocol-and-scripts)
18. [Protests, Media and Swatting at Your Home](#18-protests-media-and-swatting-at-your-home)
19. [Smart Home and Home Network](#19-smart-home-and-home-network)
20. [Fire, Arson and Life Safety](#20-fire-arson-and-life-safety)
21. [Home Office, Documents and Devices](#21-home-office-documents-and-devices)
22. [Household Members, Guests and Staff](#22-household-members-guests-and-staff)
23. [Daily Routines: Leaving, Arriving, Locking Up](#23-daily-routines-leaving-arriving-locking-up)
24. [When You Are Away](#24-when-you-are-away)
25. [Budget Tiers: What to Do First](#25-budget-tiers-what-to-do-first)
26. [Maintenance and Testing Calendar](#26-maintenance-and-testing-calendar)
27. [Home Security Audit Checklist](#27-home-security-audit-checklist)
28. [Incident Playbooks](#28-incident-playbooks)
29. [Household Fridge Card](#29-household-fridge-card)

---

## 0. What Changed 2025-2026

- **Homes are now a main target.** In Minnesota (June 2025), an attacker dressed as a police officer went to legislators' homes, killing Rep. Melissa Hortman and her husband and wounding Sen. John Hoffman and his wife. Investigators reported his notes listed people-search websites. By October 2026, candidates there had ended solo door-knocking, put event locations behind RSVPs and hired escorts ([MPR News](https://mprnews.org/story/2026/10/30/candidates-prioritize-safety-after-minn-lawmaker-shootings)).
- **Former homes, relatives' homes and old cars count.** In May 2025, fires were set at UK Prime Minister Keir Starmer's former family home (rented to a relative), at the door of a building linked to him and at a car he used to own. A resident was forced onto the roof by smoke. Two men were convicted at the Old Bailey in June 2026. The attacker was recruited via Telegram by an unidentified handler. Police said they had no evidence of state backing, while media reports alleged Russian links ([Euronews](https://www.euronews.com/2026/06/15/two-men-convicted-of-arson-plot-targeting-uk-prime-ministers-properties)). **Lesson:** sabotage and arson can be paid for online and carried out by people with no personal motive. Anyone linked to you is exposed.
- **Threat volume keeps rising.** US Capitol Police investigated nearly 15,000 concerning cases in 2025, more than 5,000 above 2024 ([Scripps News](https://www.scrippsnews.com/politics/threats-against-members-of-congress-surged-in-2025)).
- **Your Wi-Fi router reveals where you live.** In 2024, University of Maryland researchers showed that Apple's Wi-Fi positioning data reveals the locations of billions of access points, and can follow routers that move. Adding `_nomap` to your network name (SSID) asks Apple and Google to leave it out of their location databases ([TidBITS](https://tidbits.com/2024/05/22/apples-wi-fi-based-positioning-system-reveals-access-point-locations/)). See §4 and §19.
- **Drones.** In June 2026, Germany pushed for permanent counter-drone protection of the Bundestag after a rise in drone sightings ([Euronews](https://www.euronews.com/2026/06/13/drone-attack-on-bundestag-dobrindt-warns-of-growing-threat)). At home, your part is to **record and report** drones. Never interfere with them yourself (§28 M).

---

## 1. How Attacks on Homes Happen

### Who and why
| Adversary | What they want at your home | Main defenses |
|---|---|---|
| **Opportunist burglar** | Valuables, fast, with little risk | Visible deterrence, RC2 doors and windows, alarm, lighting |
| **Targeted burglar** (paid or political) | Documents, devices, evidence to blackmail you | Safes, nothing sensitive left out, alarm logs, encrypted devices (§21) |
| **Covert entry** (intelligence service, private investigator) | Copy data or place a device, leaving no trace | Monitored alarm with logs, tamper evidence, devices off and in the safe, professional sweeps |
| **Harasser / protester** | Intimidation, photos, a message | Address protection, cameras, police liaison (§18) |
| **Fixated person / attacker** | To reach you or your family | Address protection, layered delay, safe room, panic alarm, fast response |
| **Hired saboteur** | Arson or vandalism for cash | Fire protection, lighting and cameras on bins and cars, nothing flammable against walls (§20) |
| **Stalker** | Your routine, movements, family | Routine variation, tracker checks, reconnaissance awareness (§6) |
| **Swatter** | Armed police sent to your door | Police pre-registration, household protocol (§18) |
| **Insider** (cleaner, contractor, ex-staff) | Access, information, keys | Escorts, key control, offboarding (§22) |
| **Media / paparazzi** | Photos, doorstep quotes | Screening, scripts, legal remedies (§18) |

### The attack path, and where you break it
Serious attacks rarely come out of nowhere. They usually follow a path, and each step is a chance to stop them.

| Step | What the attacker needs | How you break it |
|---|---|---|
| **1. Find** | Your address | Data brokers, registries, land records, photos, Wi-Fi (§4) |
| **2. Watch** | Routine, layout, weaknesses | Notice and report reconnaissance, vary routines, cover what's visible (§6) |
| **3. Approach** | A way in unseen | Perimeter, lighting, cameras, early detection (§7, §13, §14) |
| **4. Breach** | Time and a weak spot | Rated doors, windows and locks, alarm (§8–§12) |
| **5. Act** | Access to you or your things | Night zone, safe room, safes (§15, §16, §21) |
| **6. Leave** | Getting away | Cameras for identification, fast police response, evidence (§13) |

**The earlier you break the path, the cheaper and safer it is.** Address protection (step 1) costs almost nothing and prevents everything that follows.

### Signs of hostile reconnaissance (step 2)
- The same person or car near your home at different times, especially with someone sitting inside
- People **photographing or filming** your house, gate, cameras or car
- Neighbours or staff asked about your routine, your car or when you're home
- "Wrong-address" deliveries, **ringing the bell and leaving**, or tests of how fast anyone reacts
- "Surveyors", "utility workers" or "estate agents" you didn't book
- Drones hovering near the property
- Unusual interest in your bins

 **Write down the date, time, description and plate, then report it** to your security service or police. Don't confront anyone (§28 D).

---

## 2. The Time Budget: Detect, Delay, Respond

The most important idea in home security:

> **The time from detection until help arrives must be shorter than the time your barriers hold.**

| Element | Question | Example |
|---|---|---|
| **R = Response time** | How long after an alarm until police are at your door? **Ask your local police.** | 12 min |
| **D = Detection point** | Where is the intruder first detected? | Gate / garden (early) or inside the house (late) |
| **T = Delay time** | How long do the barriers after detection hold? | Shell 5 min + night-zone door 2 min + safe room 10+ min |

**Rule:** T (from the point of detection) ≥ R.

- **If detection only happens inside the house**, every minute of door strength before that point is wasted for response purposes. That's why **perimeter and shell detection** matter (contacts on doors and windows, glass-break sensors, outdoor analytics).
- **If response is slow** (rural area, busy city at night), you need more delay: stronger inner layers or a proper safe room.

**EN 1627 test resistance times** (manual attack, defined tool set, laboratory conditions):
| Class | Resistance time | Typical tools in the test |
|---|---|---|
| RC1N | basic resistance only | bodily force |
| **RC2** | 3 min | screwdrivers, pliers, wedges |
| **RC3** | 5 min | + crowbar |
| **RC4** | 10 min | + saw, hammer, axe, battery drill |
| RC5 | 15 min | + power tools |
| RC6 | 20 min | + high-power tools |

These are **test values**, not guarantees. Real attackers bring other tools and other levels of determination. Use the classes to compare products, not to time your life.

---

## 3. Rings of Protection

```text
 ┌─────────────────────────────────────────────────────────────┐
 │ RING 0 — INFORMATION: address, photos, routine, Wi-Fi       │
 │  ┌───────────────────────────────────────────────────────┐  │
 │  │ RING 1 — NEIGHBOURHOOD & APPROACHES: neighbours,      │  │
 │  │          police, observation points                   │  │
 │  │  ┌─────────────────────────────────────────────────┐  │  │
 │  │  │ RING 2 — PERIMETER: fence, gate, lighting,      │  │  │
 │  │  │          outdoor detection, cameras             │  │  │
 │  │  │  ┌───────────────────────────────────────────┐  │  │  │
 │  │  │  │ RING 3 — SHELL: doors, windows, locks,    │  │  │  │
 │  │  │  │          contacts, glass-break            │  │  │  │
 │  │  │  │  ┌─────────────────────────────────────┐  │  │  │  │
 │  │  │  │  │ RING 4 — INTERIOR / NIGHT ZONE:     │  │  │  │  │
 │  │  │  │  │          motion, inner doors        │  │  │  │  │
 │  │  │  │  │  ┌───────────────────────────────┐  │  │  │  │  │
 │  │  │  │  │  │ RING 5 — CORE: safe room,     │  │  │  │  │  │
 │  │  │  │  │  │          safe, panic, comms   │  │  │  │  │  │
 │  │  │  │  │  └───────────────────────────────┘  │  │  │  │  │
 │  │  │  │  └─────────────────────────────────────┘  │  │  │  │
 │  │  │  └───────────────────────────────────────────┘  │  │  │
 │  │  └─────────────────────────────────────────────────┘  │  │
 │  └───────────────────────────────────────────────────────┘  │
 └─────────────────────────────────────────────────────────────┘
```

| Ring | Job | Weak if… |
|---|---|---|
| 0 Information | Nobody finds you | Your address is one search away |
| 1 Approaches | Strangers get noticed | Nobody knows what's normal on your street |
| 2 Perimeter | Detect early, deter | It's dark, overgrown, unwatched |
| 3 Shell | Delay and detect | One weak door or tilted window |
| 4 Interior | Separate sleeping from entry areas | Bedrooms open directly to the entrance |
| 5 Core | Survive until police arrive | No comms, no plan, no drill |

---

## 4. Your Address in Public Records

**Ring 0 is the cheapest and most effective ring.** Go through every source below for **you and every adult in the household**.

### Records checklist
| Source | Why it matters | What to do |
|---|---|---|
| **Residents' register** | Anyone can ask for a resident's address in many countries |  Ask your municipality (*Einwohnerkontrolle*) for a **Datensperre / Adresssperre**.  Request an **Auskunftssperre (§51 BMG)** for a threat to life or health, and object to disclosure to parties and address-book publishers (§50 BMG).  Opt out of the **open electoral register**. Anonymous registration exists if your safety is at risk. |
| **Land registry** | Shows who owns which property |  **Owner name, property and acquisition date are public without proof of interest (Art. 970 ZGB)**, and many cantons offer online lookups. Talk to a lawyer about ownership structures *before* you buy.  A legitimate interest is required.  Title registers are available to anyone.  County property records are public. |
| **Company registers** | Directors, board seats, foundations | Use an office or agent address wherever the law allows.  Companies House: apply to remove your home address from older filings. Check **scanned documents** (founding deeds, shareholder lists) for your home address. |
| **Vehicle registration** | Plate → owner → address |  Many cantons publish owner data on request by plate (online/SMS). **Ask your cantonal road traffic office to block it.** / Only released with a legitimate reason. |
| **Candidate and election lists** | Some countries publish candidates' addresses | Check before you stand. Ask whether a contact address can be used instead.  Candidates can ask that their home address not appear on ballot papers. |
| **Website legal notice** |  Impressum (§5 DDG / §18 MStV) and similar rules elsewhere require a serviceable address | Use the **office or party address**, never your home. |
| **Building permits** |  Building applications are published with owner details, and **plans are displayed publicly** | Ask the building authority how to keep **security features (safe room, alarm layout)** out of public plans.  |
| **Phone directories** | Name → address → phone | Remove entries ( local.ch, search.ch, etc.). |
| **Postal address change** | Postal services can pass new addresses to address dealers |  When filing an address change with Swiss Post, **refuse sharing with "Adressdienstleister"** in the options. Check the equivalent in other countries. |
| **Data brokers / people-search** | The Minnesota attacker's notes listed these | DeleteMe/Optery or manual opt-outs, repeated quarterly (privacy-and-anonymity-tools.md §16).  Check state laws protecting officials' addresses (e.g., New Jersey's *Daniel's Law* for covered officials). |
| **Real-estate listings** | Old sale or rental listings show **interior photos and floor plans** | Ask the agent and portals to delete them. Request removal from image archives. |
| **Street-level imagery** | Shows your house, gate, cameras, car | Request **blurring** on Google Street View and Apple Look Around. Blurring can't be undone, which is what you want. |
| **Wi-Fi location databases** | Your router's ID maps to your home | Add **`_nomap`** to your Wi-Fi name. **Don't take your old router with you when you move** — its ID gets linked to the new location. (§19) |
| **Delivery and shopping accounts** | Home address stored and shown to drivers | Delete home address, use pickup points or the office. |
| **Fitness and map apps** | Routes start and end at your front door | Private profiles, privacy zones around home, or no route sharing. |
| **Family and friends' posts** | Photos of your house, street, children's schools | Household rules (§22). |

### Test yourself every quarter
- [ ] Search your name + town, your partner's name + town, your street + name.
- [ ] Search people-search sites for each household member.
- [ ] Search image results for your house or street.
- [ ] Ask a trusted staff member to try to find your address from public sources in **one hour**. If they can, an attacker can too.

---

## 5. Choosing or Moving to a New Home

### Location criteria
| Factor | Better | Worse |
|---|---|---|
| **Police response time** | Short, with a predictable route | Remote, long or uncertain |
| **Approach** | Hard to watch the house unnoticed | Bus stop, café or parking directly opposite with a view into the house |
| **Access routes** | Two ways out by car | One dead-end access that can be blocked |
| **Visibility into property** | Not overlooked from public ground or high buildings | Street-level view into living rooms, overlooked garden |
| **Neighbours** | Stable, attentive neighbourhood | Many short-term rentals, anonymous turnover |
| **Parking** | Garage connected to the house | Street parking, long walk to the door |
| **Mobile coverage** | Two networks with good signal (for alarm and safe room) | Dead zones |
| **Fire service access** | Ladder access, hydrant nearby | Narrow access, upper floors out of ladder reach |

### House or apartment?
| | Detached house | Apartment |
|---|---|---|
| **Advantages** | Full control, room for layers, can build a safe room | Building entrance as an extra layer, neighbours close by, fewer openings, upper floors hard to reach |
| **Disadvantages** | Long perimeter, more openings, more isolation | Shared access, master keys, caretaker, less control over the building |
| **Best for** | High risk with a budget for professional security | Moderate risk, a good building with concierge or strict access control |

### Moving OPSEC checklist
- [ ] **Registry blocks before you register** the new address (§4).
- [ ] **Postal address change without third-party sharing**, or no redirect at all — tell important contacts directly.
- [ ] **Discreet removal company**, with a confidentiality agreement. Fewer workers is better.
- [ ] **No photos** of the new house, the move, the view or the street.
- [ ] **New router** (new Wi-Fi ID), SSID with `_nomap`.
- [ ] **Day one:** rekey or replace all cylinders, reprogram garage and gate remotes, reset the alarm, **remove the previous owner's smart devices** and accounts (cameras, smart locks, thermostats).
- [ ] **Before moving in:** professional security assessment . Plan the safe room and alarm during renovation, not after.
- [ ] **Renovations:** vetted contractors, staggered trades so no one sees the whole layout, nobody posts photos. Consider a sweep after the work is finished .
- [ ] **Old home:** remove your name from the old address everywhere. If relatives move in, they inherit the exposure (Starmer case) — brief them.

---

## 6. Neighbourhood and Approaches

**Map your approaches.** Draw a simple sketch of your home and the 200 m around it:
- Every **road, path and entrance** that leads to your property
- **Observation points** where someone could watch your house unnoticed: parked cars, benches, bus stops, cafés, windows opposite, hills
- **Choke points** where your car slows or stops: the gate, the garage door, junctions
- **Dark spots** along the way from parking to the front door

**Reduce what can be seen**
- Frosted or one-way film on street-facing ground-floor windows.
- **Close curtains before turning on lights** in the evening. A lit room is visible from far away.
- Don't make the study, children's rooms or the bedroom visible from the street.
- Keep the car in the garage so nobody can tell whether you're home.

**Neighbours**
- Get to know **one or two trusted neighbours**. Exchange numbers. Tell them what would be unusual (strange cars, people in the garden) and ask them to call you or the police.
- Don't share your schedule, travel plans or security details with them.
- Neighbours' cameras can be valuable evidence after an incident. A good relationship makes asking easier.

**Police**
- Ask for a **patrol note** on your address, a **direct contact** at the local station and their realistic **response time** (§2).
- Tell them about known fixated persons or recent threats.

---

## 7. Perimeter: Fences, Gates, Planting, Driveway

### Fences and walls
- **Height** around 1.8–2.0 m deters casual climbing. Higher may need permits.
- **See-through (welded mesh) vs solid:** see-through lets neighbours and patrols see in and lets you see out. Solid gives privacy but also hides an intruder. For most high-risk homes, **see-through + planting** works better.
- **Anti-climb top** (angled or rolled) where allowed.
- No climbing aids: bins, garden furniture or trees against the fence.

### Gates
- **Automatic gate** with a **local video intercom** (no cloud) at the gate.
- **Fast closing** so no second car or person follows you in.
- **Set back from the road**, so your car can leave the street completely while the gate opens. **A car waiting on the street in front of a gate is at its most exposed moment.**
- Gate remote with rolling codes. Remotes are treated like keys (§10).
- **Emergency release** locked and inaccessible from outside.
- Separate **pedestrian gate**, self-closing and self-locking.

### Planting
| Zone | Plants |
|---|---|
| Under ground-floor windows | **Thorny shrubs** (e.g., pyracantha, barberry, holly) — uncomfortable to stand in |
| Along paths and near entrances | Low (under ~1 m), so nobody can hide |
| Trees | Lower branches removed to ~2 m: a clear sightline band at eye level |
| Near the house | Nothing that helps climbing onto balconies or flat roofs |

### Driveway
- **Detection:** driveway sensor, gate contact or camera analytics (line crossing) → alert to your phone, staff or alarm-receiving centre.
- **Lighting** along the full length (§14).
- **Turning space** so you can drive out forwards.

### Outdoor detection
| Technology | Strength | Watch out for |
|---|---|---|
| Outdoor dual-tech PIR | Simple, cheap | Animals, weather |
| Active infrared beams | Long straight lines (fence lines) | Fog, vegetation growth |
| Fence vibration sensors | Detects climbing and cutting | Wind, needs a professional |
| Video analytics (line crossing, person detection) | Detects **and** shows what happened | Needs good lighting and setup |

Outdoor detection creates false alarms. **Use video verification** before anyone acts, and connect it to the night arming mode (§12).

### Mail and parcels
- **Mailbox at the gate**, not in the door (§8, §20). Lockable.
- **Parcel box** or, better, deliveries to the office or a pickup point (§4).

### Signs
- Alarm and camera warning signs deter. **No signs with names**, including "Beware of [dog's name]".

---

## 8. The Shell: Doors

### Inventory every door
Front · back · side · patio/terrace · balcony · garage (main + side door) · garage-to-house · basement/cellar · boiler room · roof hatch · conservatory. **Attackers look for the forgotten door.**

### A door is an assembly
A rated door only works if **every part is rated and installed correctly**. Look for the classification label on the frame, and get an installation certificate.

| Part | What good looks like |
|---|---|
| **Leaf** | Solid core or steel-reinforced. No thin panels. |
| **Frame** | Anchored deep into masonry at the specified fixing points. **Not held by foam alone.** |
| **Hinges** | **Hinge bolts / dog bolts** on the hinge side, so the door can't be levered out even if hinges are attacked. |
| **Lock** | **Multi-point lock** (3–5 locking points), ideally **self-locking** when the door closes — no more "pulled shut but not locked". |
| **Strike plates** | Long steel strike plates screwed deep into masonry. |
| **Cylinder + escutcheon** | **Security escutcheon with cylinder cover.** The cylinder may protrude **max. ~3 mm**. (§10) |
| **Glazing** | None near the lock, or laminated security glass (EN 356, ≥ P4A). |
| **Letterbox** | **None in the door** (key fishing, arson risk). Use an external mailbox (§20). |
| **Viewer** | Wide-angle or digital door viewer, or a local video intercom. |
| **Limiter** | Door limiter bar (stronger than a chain) for talking at the door. |

### Classes to aim for
| Door | Standard risk | High risk |
|---|---|---|
| Front / back / side | RC2 | **RC3** |
| Garage-to-house | RC2 | RC3 |
| Patio / balcony | RC2 | RC3 |
| Basement | RC2 | RC3 |
| Night-zone door (interior) | solid, lockable | RC2 |
| Safe room | — | **RC4+**  |

### Retrofitting existing doors
If you can't replace a door yet:
- **Additional lock** — a surface-mounted lock or a **crossbar lock** across the full width of the door. Use products tested to **DIN 18104-1** (surface-mounted) or **DIN 18104-2** (integrated). German police publish lists of tested retrofit products and installers.
- **Hinge-side protection** bolts.
- **Reinforced strike plate** and security escutcheon.
- **Replace glass** near the lock with laminated glass or a solid panel.

### Patio and lift-and-slide doors
- Often the weakest point. Fit **anti-lift protection**, an extra lock or bar, and a lockable handle.

### Garage
- Sectional or roller door with **anti-lift protection**.
- Fit a **release shield** so the emergency release can't be reached from outside.
- Garage side door to the same standard as the front door.
- **Garage-to-house door rated and alarmed.** Treat the garage as outside.
- Never leave the garage remote in a car parked outside.

---

## 9. The Shell: Windows, Glass and Other Openings

### Which windows matter
- All **ground-floor** and **basement** windows
- **"Climbable" windows**: above flat roofs, garage roofs, conservatories, balconies, near drainpipes, trees or pergolas
- **Balcony doors** on every floor
- Skylights and roof windows reachable from a flat roof

### What an RC2 window has
- Rated **frame and sash**
- **Mushroom-head locking pins** in steel keepers, all around
- **Lockable handle**
- Security glazing (typically **P4A**)
- Proper installation with anchoring

### Tilted is open
A **tilted window is an open window**, for intruders and for insurers. Close windows fully when you leave the room and at night. Use tilt-locks where ventilation is needed.

### Glass
| Type | Behaviour | Security value |
|---|---|---|
| Normal float glass | Shatters | None |
| **Toughened** | Breaks into small pieces | **None for security** — the whole pane falls out |
| **Laminated** (EN 356) | Cracks but holds together | Real delay. **P2A–P5A** resist thrown objects, **P6B–P8B** resist axe attack |
| Bullet-resistant (EN 1063) | |  specialist |
| Blast-resistant (EN 13541) | |  specialist |
| **Security film** | Holds broken glass | Cheaper retrofit. Some films are tested with specific installation |

### Retrofitting windows
- Additional window locks and hinge-side protection tested to **DIN 18104-1/-2**.
- Lockable handles.
- Window contacts that report **open, closed and locked** status to the alarm (§12).

### Other openings
- **Shutters:** with **lift protection** (*Hochschiebesicherung*). Motorised shutters need a manual way to open them from inside in case of fire.
- **Light wells / basement grates:** secured against lifting from outside.
- **Bars and grilles:** they must **open from inside** for fire escape. Keep the key next to the window, out of reach from outside.
- **Cat flaps:** far from door handles and keys, or electronic with a locked mode.
- **Ventilation openings, coal chutes, old service hatches:** check for anything big enough for a person or an arm.

### Privacy at windows
- Ground-floor street-facing windows: frosted or privacy film.
- Curtains or blinds in every room that's lit at night.

---

## 10. Locks, Cylinders and Key Systems

### Cylinder quality
- **EN 1303** grades cylinders for **key security** and **attack resistance**. Choose the top grades. UK equivalents: **TS 007 3-star** or **SS312 Diamond**. Netherlands: **SKG\*\*\***.
- **Drill, pick and snap protection.**
- **Flush fit:** the cylinder must not protrude more than ~3 mm. A protruding cylinder is a weak cylinder.
- **Security escutcheon** with a cylinder cover on the outside.

### Restricted key systems
- **Patented key profile**, copies only through the manufacturer or an authorised dealer on presentation of the **security card**.
- Keep the **security card in your safe**, never with the keys.
- Ask the dealer to **notify you** if someone requests copies.

### Master key systems — know who else has a key
- Apartment buildings, offices and some rentals use **master key systems**. A master key opens your door too.
- Ask the landlord or building manager **who holds master keys**. With permission, fit **your own cylinder** that isn't part of the system. Keep the original to reinstall when you leave (§11).

### Electronic / mechatronic cylinders
- **Advantages:** an **audit trail** (who opened when), **instant revocation** of lost keys, time-limited access for cleaners and contractors.
- **Requirements:** works **offline** (no cloud dependency), battery warnings, a mechanical or emergency backup, regular log review.

### Smart locks
- Only as an **addition** to a rated door. Must be **local-only**, with Bluetooth/Wi-Fi hardened and a mechanical restricted-key fallback.
- Avoid models that need a cloud account to work.
- Disable **auto-unlock** and "unlock when nearby" features.

### Keypads
- Codes get observed and keys wear visibly. **Shield the keypad** when typing, **change codes** regularly and whenever someone leaves, and give each person their own code.

### Key discipline
- [ ] **Never post photos of keys.** Keys can be copied from a photo.
- [ ] **No key safes** or hidden keys outside.
- [ ] **Spare keys** in the home safe, not with a neighbour.
- [ ] **Key register:** key number, holder, date issued, date returned, signature.
- [ ] Car key fobs and house keys **stored away from the front door**, car fob in a **signal-blocking pouch**.
- [ ] **Lost key = rekey**, no exceptions (§28 J).

---

## 11. Apartments and Shared Buildings

**The building entrance is your outer shell, and you share it.**

| Risk | Rule |
|---|---|
| **Buzzing people in** | Never open the building door for someone you don't know. "Delivery" goes to the pickup point. |
| **Holding the door** | Don't hold the door for strangers, and don't let anyone follow you in. Politely is fine, but every time. |
| **Name on bell and mailbox** | Initials or a neutral label where the house rules allow. |
| **Floor** | Avoid the **ground floor** (window access) and the **top floor if there's roof access**. Middle floors are best. |
| **Master keys** | Know who holds them (caretaker, management, fire brigade key box). Your own cylinder with permission (§10). |
| **Apartment door** | RC2/RC3. **Apartment doors are often fire-rated too** — replacements must keep the fire rating. Talk to the landlord.  |
| **Balconies** | Check access from neighbouring balconies, the floor below and fire escapes. |
| **Garage** | Wait for the gate to close behind you. Watch for people walking in on foot. |
| **Caretaker and building staff** | Brief one trusted person, discreetly. No access to your flat without you present. |
| **Building renovations** | Tradespeople in the building: extra caution, especially with access to service shafts and the roof. |
| **Mail room** | Collect mail daily. Nothing sensitive delivered there. |
| **Lifts and stairwells** | Don't enter a lift with someone who makes you uneasy. Wait for the next one. |

**Concierge buildings:** brief the concierge on your visitor protocol (no one is let up or told whether you're home without your confirmation).

---

## 12. Alarm System Design

### Step 1 — Grade and installer 
- **EN 50131 Grade 2** for a normal home, **Grade 3** for high-risk homes. Germany also uses **VdS** classes.
- **Certified installer** ( member of the **SES**, the Swiss association of security system installers;  police-listed or VdS-recognised installer;  **NSI** or **SSAIB** certified) with a **maintenance contract**.

### Step 2 — Zones
| Zone | Covers | Armed |
|---|---|---|
| **Shell** | Door contacts, window contacts, glass-break, vibration | Away + Night |
| **Interior entry** | Motion in hallways and the ground floor | Away + Night |
| **Night zone** | Motion in upstairs hallways | Away only |
| **Outdoor** | Beams, analytics, gate | Night (with video verification) |
| **24-hour** | Panic, tamper, fire, CO, water, safe | Always |

### Step 3 — Detectors
| Detector | Detects | Notes |
|---|---|---|
| **Magnetic contact** | Door/window opened | On every opening in the shell |
| **Lock/bolt contact** | Door actually **locked** | Prevents arming with an unlocked door |
| **Acoustic glass-break** | Glass breaking | Covers several windows per room |
| **Vibration/shock** | Attack on door, window, wall, safe | Detects **before** entry |
| **PIR motion** | Body heat moving | Pet-immune versions exist |
| **Dual-tech (PIR + microwave)** | Motion, fewer false alarms | Good for difficult rooms |
| **Curtain detector** | Narrow beam along windows | Lets you move inside while windows are protected |
| **Smoke / heat / CO** | Fire, carbon monoxide | Connect to the alarm-receiving centre |

**Shell detection is the most valuable:** it detects the attack **before** the intruder is inside (§2).

### Step 4 — Arming modes
| Mode | When | Armed |
|---|---|---|
| **Away** | Nobody home | Everything |
| **Night** | Everyone in bed | Shell + ground floor + outdoor. Night zone free. |
| **Home** | Daytime, at home | Shell only (doors/windows), so you can move freely |

**Arm the shell whenever you're home.** Many home attacks happen while people are inside.

### Step 5 — Panel, keypads, entry delay
- **Control panel** hidden inside a protected zone, not visible from the entrance and not reachable before the alarm triggers.
- **Keypad** not visible through windows or the door.
- **Short entry delay** (as short as practical), only on the main entry route.

### Step 6 — Signalling and monitoring
- **Dual path**: wired internet + cellular (ideally two networks), with **supervision** (the centre notices if the connection is lost) and **jamming detection**.
- **Alarm-receiving centre** certified to **EN 50518**, staffed 24/7, with **video/audio verification** and a direct line to police.
- Ask how **police respond to alarms** in your area. Many forces respond only to **verified** alarms.
- **Keyholder list:** who the centre calls, in what order. Keep it short and up to date.

### Step 7 — Panic and duress
- **Fixed panic buttons:** bedroom, front door, study, safe room.
- **Wearable panic pendants** for you and your partner (and older children if appropriate).
- **Silent** panic (no siren) for situations where a siren could escalate things.
- **Duress code:** looks like a normal disarm, silently calls for help. **Everyone who has a code knows theirs.**

### Step 8 — Power, sirens, wiring
- **Battery backup** for the panel and communicators (ask for hours of standby), plus a UPS for the network gear the alarm depends on.
- **Indoor siren** (disorients) + **outdoor siren with strobe** (deters, shows police which house).
- **Wired** is more robust. **Wireless** is acceptable if Grade 2/3 certified, encrypted, supervised and jamming-aware.

### Step 9 — Users and codes
- **One code per person.** Never shared.
- **Change codes** when staff, cleaners or contractors change (§22).
- Review the **event log** monthly: who armed, who disarmed, when.

### Step 10 — False alarms
- False alarms make police slower and you careless. Fix the causes: pets, drafts, heaters, curtains, spiders on detectors, unlocked doors.
- **Train everyone** who uses the system, including staff.

---

## 13. Video Surveillance Design

### Purpose first
Each camera has a job: **deter**, **detect**, **verify** or **identify**. A camera without a job is clutter.

### DORI — how much detail you need
Based on **IEC/EN 62676-4**, measured in **pixels per metre (ppm)** across the scene.

| Level | ppm | You can… | Use |
|---|---|---|---|
| **Detection** | 25 | See that a person is there | Garden, fence line |
| **Observation** | 62 | See what they're doing, clothing | Driveway, side areas |
| **Recognition** | 125 | Recognise someone you know | Paths, side entrances |
| **Identification** | 250 | Identify a stranger beyond reasonable doubt | **Front door, gate, every entrance** |

**Quick calculation:** ppm = horizontal pixels ÷ scene width in metres.
- 4 MP camera (2560 px) covering a **4 m** wide doorstep → **640 ppm** → identification 
- The same camera covering a **20 m** wide garden → **128 ppm** → recognition only
- A wide-angle "see everything" camera rarely identifies anyone. **Use more cameras with narrower views at entrances.**

### Placement plan
| Location | Level | Notes |
|---|---|---|
| **Gate / driveway entry** | Recognition + vehicle | Plate capture needs a dedicated licence-plate camera and setup |
| **Front door** | **Identification** | Face height. Mount ~2.0–2.5 m, **not too steep** — steep angles show only the top of heads and caps |
| **Back / patio / side doors** | Identification | Same as front |
| **Side passages, bins, car** | Recognition | Also covers arson risks (§20) |
| **Garden, fence line** | Detection / observation | With analytics for alerts |
| **Interior** |  Avoid | Only the entry hallway if needed, **privacy mode when you're home**. Never in living rooms, bedrooms or the study (§21) |

### Night vision and light
- **IR** (black-and-white): invisible light, but reflects off eaves, walls and windows. **Never place a camera behind glass.**
- **Full-colour with white light:** better identification, also deters.
- **WDR** (wide dynamic range) for doors with bright backlight.
- Test every camera **at night** before accepting the installation.

### Recording
- **Local NVR** in a **locked, hidden place inside a protected zone**, on a **UPS**. Burglars steal recorders.
- **Event clips copied off-site** (encrypted, to your own server or a trusted private location) so evidence survives if the NVR is taken.
- **Tamper alerts:** a camera going offline or being covered triggers an alarm.
- **Time sync** (accurate timestamps matter for evidence).
- **Retention** as short as the law requires (see *Law* below), with immediate export when something happens.

### Network
- **Wired PoE**, not Wi-Fi (Wi-Fi can be jammed).
- **Separate VLAN** with **no internet access** for cameras (§19).
- **No cloud, no P2P, no UPnP.** Many cheap cameras "phone home" — block it.
- Unique strong passwords, firmware updates, unused services disabled.
- Remote viewing **only through your own VPN** (e.g., WireGuard on your router).

### Brands
- **Avoid cloud-first consumer systems** (Ring, Nest, Arlo cloud) — removed in this edition.
- **Avoid Hikvision and Dahua** for a politician's home: the US FCC banned new authorisations of their equipment in 2022, and the UK government removed them from sensitive sites the same year.
- Options with local operation: **Axis** (Sweden), **Mobotix** (Germany), **Ubiquiti UniFi Protect**, **Synology Surveillance Station**, **Frigate** (open source, local AI detection).

### Who watches?
**Recording is evidence. Watching is protection.**
- Alerts (person at night, line crossing) to the **alarm-receiving centre** for video verification, or to a staff/household rota.
- At night, **outdoor alerts + video verification** linked to the alarm (§12).

### Law
-  Private video surveillance falls under the **revDSG**. See FDPIC/EDÖB guidance: film your own property, keep public ground and neighbours out, post signs, keep retention short.
-  **GDPR** applies. The EU Court of Justice ruled in ***Ryneš* (C-212/13, 2014)** that a home camera filming public space isn't covered by the "household" exemption.
- Use **privacy masks** to black out neighbours' windows and public pavement.

### Evidence export procedure
1. Export the clip **immediately** (before overwrite), with the original timestamps.
2. Note **who exported it, when, and from which camera**.
3. Keep the original file unchanged. Work only on copies.
4. Hand a copy to police and log that you did.

---

## 14. Lighting

| Layer | Type | Purpose |
|---|---|---|
| **Perimeter** | Low-level dusk-to-dawn | No dark approach, cameras get light |
| **Approaches** (driveway, paths) | Motion-activated, bright | Deterrence, alerts you, lights up faces |
| **Entrances** | Constant + motion boost | Identification at the door |
| **Façade / garden** | Motion-activated | Nobody hides near walls |
| **Interior** | Timers / local smart plugs | Home looks occupied |

**Rules**
- **Mount high**, out of reach, with protected fixtures.
- **No glare** into your cameras, into neighbours' windows, or into your own eyes at the door.
- Use light colour and quality that give **good colour on camera**.
- **Backup power** for key lights (UPS or battery fixtures).
- Light the **path from the car to the door** completely.

---

## 15. Interior Zoning and the Night Zone

Split the home into a **day zone** (entrances, living areas) and a **night zone** (bedrooms).

- **Night-zone door:** a solid, lockable door between the entrance areas and the bedrooms. Lock it at night. It gives you seconds to minutes — often enough to reach the safe room and call for help.
- **Bedrooms** away from entrances. **Avoid ground-floor bedrooms** in high-risk homes.
- **Children's rooms near the parents' room**, inside the night zone.
- **Route to the safe room** short, inside the night zone, usable in the dark.
- **At night in the bedroom:** phone charging, torch, panic pendant, glasses, shoes, a fire blanket and the paper contact card.
- **Study lockable**, not on the entry route (§21).
- **Interior layout is information.** Keep it out of photos, listings, building plans and contractors' hands (§4, §5).

---

## 16. The Safe Room

### What it is — and isn't
- A strengthened room that **buys time until police arrive** (§2).
- **Not a hiding place for days**, and **never a shelter from fire**. If there's fire, get out.

### When to use it
- Someone is **inside the house** or **actively breaking in**, and you can't leave safely.
- An alarm at night with signs of a real intrusion (sounds, verified video).

### Location
- **Reachable within seconds** from the bedrooms, ideally in the night zone.
- **Interior room** with solid (masonry/concrete) walls, or reinforced if walls are lightweight.
- **No exterior windows**, or windows secured but **openable from inside** as an emergency exit.

### Construction 
| Element | Requirement |
|---|---|
| **Walls, floor, ceiling** | Masonry/concrete, or reinforced with steel or ballistic panels by a professional. **Plasterboard walls are no barrier.** |
| **Door** | Rated **RC4** or higher (higher threat → higher class), steel frame anchored into the structure, hinges protected, door design chosen by the installer to resist forcing. |
| **Lock** | Multiple bolts, operated **only from inside**, no external cylinder (or one that can be blocked from inside). |
| **Ventilation** | Enough air for the planned number of people and time. |
| **Power** | Lighting and chargers on battery/UPS. |
| **Camera view** | A screen or tablet on the local network showing the cameras, so you can see when police arrive. |

### Communications — the most important part
- **Panic button** with its own **cellular path** to the alarm-receiving centre.
- **Two mobile phones on different networks**, permanently charging.
- **Landline** if available, but don't depend on it — outside lines can be cut.
- A **paper card** with the address, emergency number, security contact and a description of the household (for police).

### Supplies
| Item | Why |
|---|---|
| Water | Waiting may take time |
| First aid + bleeding control kit (tourniquet, haemostatic dressing) | Injuries before reaching the room |
| Essential medication | Chronic conditions, children |
| Torch + spare batteries | Power can fail |
| Fire extinguisher | Small fires near the room |
| Warm blankets, shoes | Night-time escape |
| Spare glasses | You'll grab nothing on the way |

### Procedure
1. **Everyone to the safe room**, door locked. Roll call.
2. **Panic button + call the emergency number. Stay on the line.** Give your address, the number of people, where you are, and any description of intruders.
3. **Don't come out** until the **emergency operator confirms** police are at the door, or police identify themselves in the agreed way.
4. Tell police **what you look like and where you are** so you're not mistaken for an intruder.

### Discretion and drills
- **Few people know** the safe room exists. Contractors are vetted, plans aren't published (§4).
- **Drill twice a year, once at night**, with everyone, including children.

### Budget alternative
A **lockable interior bathroom or bedroom with a solid door**, an extra lock, a charged phone and a panic pendant is much better than nothing.

---

## 17. At the Door: Visitor Protocol and Scripts

### House rules
-  **Never open the door to unexpected visitors.** Talk through the intercom or door viewer.
- **At night: nobody gets in** who wasn't expected, full stop.
- **Children never answer the door.**
- **Verify by calling back** on a number **you** look up, never one the visitor gives you.
- **Nobody gets in to "just check something".**

### Scripts
| Visitor | Script |
|---|---|
| **Unknown person** | "I can't open the door. Please contact the office at [number]." |
| **Courier / delivery** | "We don't accept deliveries here. Please take it to the pickup point." |
| **Utility / repair worker** | "I didn't book anything. What's your name and ID number? I'll call your company to confirm." |
| **Unexpected police** | "I'm calling the emergency number to confirm. Please wait a moment." Then call. Keep calm and polite. |
| **Journalist** | "Please contact my press office at [number]." Then close the conversation. |
| **Protester** | Don't engage. Go inside, call police (§18). |
| **"Emergency, please help"** | "I'm calling an ambulance/the police for you right now." **Call — but don't open.** |
| **Someone claiming to know you / a family member** | "Please call [family member] directly." Use the family code word if relevant (§22). |

### After any unusual visit
Log it: date, time, description, what they said. Save camera footage. Report patterns (§28 D).

---

## 18. Protests, Media and Swatting at Your Home

### Protest at your home
1. **Stay inside.** Lock doors and gate. Close curtains. Keep children away from windows.
2. **Call the police.** Report numbers, behaviour, any threats.
3. **Record from inside** with cameras. Don't film from the window in view.
4. **Don't engage, don't post, don't comment** while it's happening.
5. Inform neighbours and your security contact.
6. **Leave only with police help** if needed, via a route police agree.
7. Afterwards: document damage, save footage, file a report.

Rules on protests outside private homes differ by country. Police can often impose conditions. Ask your security service in advance what applies.

### Media doorstepping
- **Script:** "Please contact my press office." Don't stop, don't answer questions.
- Never let journalists onto the property.
- Harassment by media may breach privacy law or press codes ( personality rights, Swiss Press Council;  IPSO code on harassment). Your press office can intervene.

### Swatting
**Swatting** is a fake emergency call that sends armed police to your home.

**Prepare**
- [ ] Ask your local police to **put a note on your address** that you're at risk of swatting, with a contact who can confirm quickly.
- [ ] Brief everyone in the household on the protocol below.

**If armed police arrive**
1. **Follow every command.** Keep **hands visible and empty**. No phone or objects in your hands.
2. **No sudden movements, don't run, don't argue.**
3. Calmly say who you are and that you may be the target of a **swatting call** and that your address is registered with police.
4. Stay calm and cooperative until they've verified the situation.
5. Afterwards: file a report and tell your security service.

---

## 19. Smart Home and Home Network

### Topology
```text
 Internet (ISP modem in bridge mode) ── + cellular backup
        │
 ┌──────┴───────────────────────────────┐
 │ Your own firewall/router             │  OPNsense / pfSense / OpenWrt
 │ (in a locked cabinet)                │  UPnP off, WPS off, admin only from wired LAN
 └──┬──────┬──────┬──────┬──────┬───────┘
    │      │      │      │      │
 Trusted  Work   IoT  Security Guest
 (your   (official (TV,  (cameras, (visitors,
 devices) devices) smart  NVR, alarm) staff phones,
                   home)  NO internet  contractors)
```

| Network | Can reach | Can't reach |
|---|---|---|
| **Trusted** | Internet, NVR (view only) | Work devices |
| **Work** | Internet / institution VPN | Everything else at home — follow your institution's rules, or use a separate line |
| **IoT** | Local smart-home hub | Trusted, Work, Security. Internet only if strictly needed |
| **Security** | Alarm-receiving centre only (alarm), nothing (cameras) | Internet, all other networks |
| **Guest** | Internet only | Everything at home. Client isolation on |

### Wi-Fi
- **WPA3**, long passphrase, **no WPS**.
- **Neutral network name** (not your name or address) **ending in `_nomap`** (§0, §4).
- **Guest network** for visitors, staff phones and contractors. **Change its password** when staff change.
- **New router when you move** (§5).

### Router and firewall
- Your own firewall behind the ISP modem. **UPnP off.** Firmware updates. Admin access only from wired LAN.
- Encrypted DNS (Quad9 or similar — privacy-and-anonymity-tools.md §9).
- **Router, NVR, alarm panel and switch in a locked cabinet** on a **UPS**.

### Smart home
- **Local-only:** Home Assistant with Zigbee / Z-Wave / Thread devices. No cloud accounts.
- **No cloud voice assistants** (removed in this edition) and **no smart speakers** in rooms used for conversations (physical-security.md §15).
- **Smart TVs** on the IoT network or offline. Disable microphones and cameras.
- **Baby monitors:** local-only, no cloud app.
- **Printers** on the trusted network, cloud printing off.
- **Alarm and cameras never depend on Wi-Fi or a cloud service.**
- **Remove the previous owner's devices** and accounts (§5).

---

## 20. Fire, Arson and Life Safety

Fire is the most likely home emergency, and **arson is a known tool of intimidation and paid sabotage** (Starmer case, §0).

### Detection
- **Interlinked smoke alarms** (EN 14604) in every bedroom, hallway and on every floor.
- **Heat detector** in the kitchen and garage.
- **CO alarm** (EN 50291) near boilers, fireplaces and sleeping areas.
- **Connect fire detection to the alarm-receiving centre** so the fire service is called even when you're away or asleep.

### Arson-specific protection
-  **No letterbox in the door.** If you have one, seal it or fit an internal **fire-resistant letterbox container**.
- **Bins** stored away from walls, doors and windows, ideally in a locked enclosure.
- **Nothing flammable against the house:** firewood, garden furniture, cardboard, fuel.
- **Car parked away from the house** and garage door where possible. A burning car spreads to the building.
- **Cameras and motion lighting** covering bins, cars and doors.
- **Self-closing fire door** between garage and house.

### Suppression
- **Fire extinguisher** (foam or ABC) on every floor and in the kitchen and garage. **Fire blanket** in the kitchen.
- **Residential sprinklers or water mist** for high-risk homes .

### Escape
- **Two escape routes per floor.** Escape ladders for upper bedrooms if needed.
- **Keys for window locks and grilles** next to the window, out of reach from outside.
- **Fire drill** once a year. Children practise too.
- **Never shelter from fire in the safe room.** Fire = get out.

### Power, gas, water
- Everyone knows where the **main switches and valves** are.
- **UPS** for alarm, network and key lighting. Consider a backup power plan for long outages.

---

## 21. Home Office, Documents and Devices

### The study
- **Lockable door**, not on the entry route, no window facing the street.
- **Clean desk:** nothing left out when you leave the room.
- **Safe** (EN 1143-1 Grade I+, anchored) and **P-5 shredder** in the room (physical-security.md §13–§14).
- **No smart devices**, no indoor cameras, no voice assistants.
- **Privacy filter** on screens. Screens not visible from windows.

### Paper
Follow physical-security.md §12: labels, numbered copies, single sheets on hard surfaces, same-day shredding, never in household waste.

### Devices
- **Full-disk encryption** on everything.
- **Shut down** (not sleep) at night and when you leave the house. Encryption only fully protects a powered-off device.
- Devices you don't take with you go **into the safe**.
- **Tamper evidence:** seal laptop screws with glitter nail polish and photograph the pattern, or use tamper-evident tape on the case. Check before use. If anything looks different, don't use the device — report it.
- **Official devices:** follow your institution's rules. Don't mix them with private devices on the same network (§19).

### Video calls
- Your background shows your home: layout, valuables, the view from windows, children's things. **Use a neutral wall or background blur.** Never show the street view from a window.

---

## 22. Household Members, Guests and Staff

### Household rules
| Who | Rules |
|---|---|
| **Partner** | Same address protection, own panic pendant and codes, knows all protocols, own threat awareness at work |
| **Children** | Never open the door, family code words, school pickup list (physical-security.md §20), no location sharing with friends |
| **Teenagers** | **No geotags**, **Snap Map in Ghost Mode**, no photos of the house/street/school, no posting where they are in real time, friends' visits known to parents |
| **Older relatives** | Brief them on phone scams and doorstep tricks; they're a route to you |
| **Pets** | A barking dog is a real early warning. Don't publish the dog's name or walk routine |

### Code words
- **"It's really me"**: proves identity on calls and messages (against deepfakes and kidnapping scams).
- **"I'm in trouble"**: a harmless-sounding phrase meaning "call for help now".
- **Change them** if they may have been revealed.

### Guests and parties
- **Guest list.** At larger events, a staff member checks names at the door.
- **No photos posted** of the house, rooms or the view.
- Guests don't enter the study or night zone.

### Staff and service providers
| Role | Key rules |
|---|---|
| **Cleaners** | Vetted, own code (time-limited if possible), never alone in the study, papers locked away before they arrive |
| **Babysitters / au pairs** | Vetted, know the visitor protocol and emergency plan, no posting, no guests |
| **Gardeners** | No house keys if not needed. Ladders and tools locked away after work |
| **Contractors** | Booked by you, escorted, checklist below |

### Contractor checklist
**Before:** verify the company through its published number · ask for names of workers · lock away papers and devices · close the study.
**During:** someone present at all times · contractors only in agreed areas · no photos.
**After:** check windows and doors are locked · check for anything **moved, added or left behind** · review alarm logs and camera footage if in doubt.

### Offboarding (same day)
Keys and cards returned and checked against the register · **codes changed** (alarm, gate, keypad, Wi-Fi guest) · rekey if any key is missing · electronic cylinder access revoked (physical-security.md §21).

---

## 23. Daily Routines: Leaving, Arriving, Locking Up

### Leaving
- [ ] **Check the cameras** before you go out. Anyone waiting? Unknown cars?
- [ ] Open the garage only when you're ready to drive. **Close it behind you**, and watch the gate close.
- [ ] Don't linger in the driveway or on the doorstep (phone calls, packing the car).
- [ ] **Vary departure times** where you can.

### Arriving
- [ ] **Look from a distance** before you arrive: gate open? Lights off that should be on? Door or window marks? Unknown cars?
- [ ] **If anything is wrong, drive past and call** (§28 B).
- [ ] Keys or remote ready. **Gate and garage closed behind you immediately.**
- [ ] Staff or family call ahead if they expect you, so an unexpected arrival stands out.

### Lock-up routine (every night)
- [ ] All doors **locked** (not just closed)
- [ ] Windows **closed, not tilted**. Ground-floor shutters down.
- [ ] Garage and gate closed
- [ ] Night-zone door locked
- [ ] Alarm in **Night** mode
- [ ] Keys and car fob away from the door, fob in the pouch
- [ ] Phones charging in the bedroom, panic pendant within reach
- [ ] Outdoor lighting on automatic
- [ ] Bins not left out overnight

### Morning
- [ ] Disarm, check overnight **camera events and alarm log**.
- [ ] Collect mail. Look for anything unusual around the house.

---

## 24. When You Are Away

### Before
- [ ] **Don't announce trips** publicly or to service providers who don't need to know.
- [ ] **Mail** collected daily by a trusted person or held by the post office.
- [ ] **Timer lights** in a natural pattern. Shutters as you'd normally have them.
- [ ] Alarm **Away**, keyholder list updated, **alarm-receiving centre informed**.
- [ ] Camera alerts routed to a staff member or the centre.
- [ ] Car in the garage. Nothing visible that shows you're gone (bins, piled-up parcels).
- [ ] **House sitter** only if vetted and briefed on all protocols.
- [ ] Sensitive papers and devices in the safe or with you.

### During
- **No posts** that reveal you're away. Post afterwards.
- Someone checks the house regularly (outside only, unless agreed).

### Returning
- Check cameras and alarm logs **before** you arrive.
- Look from a distance (§23). Anything wrong → **don't go in**, call police (§28 B).
- After entry: quick check of doors, windows, safe and study.

### Second homes and holiday homes
Same standards, or **nothing sensitive stored there**. Assume an empty house is easier to enter unnoticed.

---

## 25. Budget Tiers: What to Do First

| Tier | Effort / cost | Measures |
|---|---|---|
| **0 — Free, one weekend** | Time only | Address and registry blocks (§4) · data-broker removal · `_nomap` · remove spare key outside · trim hedges · lock away ladders · neutral doorbell · lock-up routine · door protocol and scripts · family code words · police contact and response time · fire escape plan |
| **1 — Low** | Small hardware | Motion lights · door viewer / limiter · window locks and lockable handles · retrofit locks (DIN 18104) · interlinked smoke + CO alarms · extinguishers · small anchored safe · P-5 shredder · signal pouch for car fob |
| **2 — Medium** | Professional installation | **Monitored alarm (Grade 2–3)** with panic and duress · **RC2/RC3 front and back doors** · high-security cylinders with restricted keys · local camera system on the entrances · own firewall + VLANs · night-zone door |
| **3 — High** | Building work | RC3 throughout the shell · laminated glazing · perimeter fence and automatic gate · outdoor detection with video verification · **safe room** · fire suppression · professional security assessment |
| **4 — Protective** | Ongoing professional service | Professional threat assessment · regular sweeps · protective detail or residential guards · 24/7 video monitoring · relocation if needed |

**Order of priority:** Tier 0 completely → alarm and doors from Tier 2 → the rest of Tier 1 → Tier 3 as risk and budget require.

---

## 26. Maintenance and Testing Calendar

| When | Task |
|---|---|
| **Daily** | Lock-up routine (§23) · morning check of camera events |
| **Weekly** | Doors lock smoothly (a door that sticks gets left unlocked) · cameras show a clear picture |
| **Monthly** | Alarm test with the alarm-receiving centre · test panic buttons and pendants · test smoke and CO alarms · check UPS status · check NVR recording and timestamps · router and camera firmware updates · review alarm event log |
| **Quarterly** | Review codes and key register · data-broker and self-search check (§4) · trim vegetation · check all lighting · household drill (door protocol or safe room) · update keyholder list |
| **Yearly** | Professional alarm service · service door and window hardware (adjust and lubricate) · **night-time safe room drill** · fire drill · replace batteries in detectors · review this whole guide against your current threat level · professional assessment  |
| **After any change** | Staff change → codes and keys (§22) · lost key → rekey (§28 J) · incident → review what failed and fix it · new threat → re-assess with security service |

---

## 27. Home Security Audit Checklist

One point per ticked item. Be honest.

### Ring 0 — Information (10)
- [ ] Residents' register blocked for all adults
- [ ] Land, company and vehicle records checked and minimised
- [ ] Data-broker removal running, re-checked within 3 months
- [ ] No home address on websites, legal notices, candidate lists, letterheads
- [ ] Street-level imagery blurred
- [ ] Old real-estate listings removed
- [ ] Wi-Fi name neutral with `_nomap`
- [ ] Deliveries go to office or pickup point
- [ ] Household social-media rules agreed and followed
- [ ] Self-search test passed (nobody found the address in an hour)

### Ring 1 — Approaches (5)
- [ ] Approaches and observation points mapped
- [ ] One or two trusted neighbours briefed
- [ ] Police contact, address note and known response time
- [ ] Street-facing windows don't show the interior at night
- [ ] Reconnaissance signs known by the household and logged

### Ring 2 — Perimeter (7)
- [ ] No hiding places near entrances, sightlines clear
- [ ] Motion lighting on all approaches and entrances
- [ ] Climbing aids locked away
- [ ] Gate/fence appropriate to risk, gate closes quickly
- [ ] Mailbox outside, no letterbox in the door
- [ ] Bins and flammables away from walls
- [ ] Outdoor detection or analytics with verification (high risk)

### Ring 3 — Shell (10)
- [ ] Every door inventoried
- [ ] Main doors RC2 (RC3 high risk), correctly installed
- [ ] Hinge-side protection and strong strike plates
- [ ] Patio/balcony doors with anti-lift protection
- [ ] Ground-floor and climbable windows RC2 or retrofitted
- [ ] Laminated glass near locks
- [ ] High-security flush cylinders with restricted keys
- [ ] Key register, no outside spare key, rekey policy
- [ ] Garage door secured, release shielded, garage-to-house door rated
- [ ] Basement, light wells, skylights secured

### Ring 4 — Interior and systems (12)
- [ ] Monitored alarm, EN 50131 Grade 2/3, certified installer
- [ ] Shell detection (contacts + glass-break) on all openings
- [ ] Night mode used every night
- [ ] Panic buttons fixed + wearable, duress code known
- [ ] Dual-path signalling with supervision
- [ ] Individual codes, changed on staff change
- [ ] Local cameras with identification-level coverage at every entrance
- [ ] NVR hidden, on UPS, with off-site event copies
- [ ] Cameras on isolated network, no cloud
- [ ] Night-zone door lockable
- [ ] Own firewall, VLANs, guest network
- [ ] No cloud voice assistants or smart speakers

### Ring 5 — Core and preparedness (10)
- [ ] Safe room (or budget alternative) with independent comms
- [ ] Safe room supplies complete
- [ ] Safe room drill done in the last 6 months, once at night
- [ ] Anchored safe for documents, keys, devices
- [ ] Interlinked smoke + CO alarms, connected to monitoring
- [ ] Extinguishers, fire blanket, escape plan, ladders where needed
- [ ] Bleeding control kit and trained household members
- [ ] Door protocol and scripts known by everyone
- [ ] Swatting note with police and household briefed
- [ ] Paper contact card in safe room, wallet and grab bag

### Score
| Points (of 54) | Level |
|---|---|
| 0–15 |  **Exposed** — start with Tier 0 this weekend |
| 16–30 |  **Basic** — book the alarm and door upgrades |
| 31–42 |  **Solid** — close remaining gaps, start drills |
| 43–50 |  **Strong** — maintain, test, professional review |
| 51–54 |  **High-risk ready** — keep it that way |

---

## 28. Incident Playbooks

### A. Intruder inside while you're home
1. **Don't investigate.** Don't search the house, don't confront.
2. **Everyone to the safe room** (or the night zone) and lock the door.
3. **Panic button + emergency call.** Stay on the line. Address, number of people, where you are.
4. **Stay inside** until the operator confirms police are there.
5. Describe yourselves to police before you come out.
6. Afterwards: preserve the scene, don't touch anything, export footage (§13).

### B. Signs of a break-in when you arrive
1. **Don't go in.** The intruder may still be inside.
2. Move away to a safe place (car, neighbour, public place) and **call police**.
3. Check cameras remotely if you can — **from a safe place**.
4. Enter only with police. Touch nothing.
5. Afterwards: inventory (safe, study, papers, devices), rekey, change codes, consider a sweep (§15 of physical-security.md).

### C. Someone trying to get in (door or window attack)
1. **Panic button + emergency call.**
2. Move away from the door/window **into the night zone or safe room.**
3. Don't open, don't argue through the door.
4. Stay on the line until police arrive.

### D. Suspicious person or vehicle watching the house
1. **Don't confront.** Observe from inside.
2. Note **time, description, plate**, take camera footage.
3. Report to your security service or police — **today**, not "if it happens again".
4. Tell household members and staff to be alert. Check the log for earlier sightings.

### E. Protest at your home
See §18. Inside, locked, police called, record from inside, don't engage.

### F. Swatting — armed police at the door
See §18. Hands visible and empty, follow commands, calmly mention swatting and the address note.

### G. Unexpected "police" or "utility worker" at the door
1. Don't open.
2. Call the **emergency number** (police) or the **published company number** (utility) to confirm.
3. If not confirmed: tell them through the door that police are on the way. Log it, save footage, report.

### H. Fire or arson
1. **Get everyone out.** Call the fire service.
2. Don't fight anything larger than a small, contained fire.
3. Don't go back in.
4. If arson is possible: tell police and your security service, save footage, don't disturb the scene.

### I. Suspicious package at the door
1. Don't touch, open or move it.
2. Keep everyone away from that side of the house. Leave if it's near the entrance.
3. Call police. See physical-security.md §11.

### J. Lost or stolen keys
1. **Rekey** affected cylinders (restricted system = faster) **today**.
2. If house key and address were together (bag, car): treat it as urgent — **extra alarm vigilance** until rekeyed.
3. Revoke electronic keys, change keypad codes.
4. Update the key register.

### K. Alarm triggers while you're away
1. **Don't go home alone to check.** Let the alarm-receiving centre and police verify.
2. Check cameras remotely.
3. A keyholder goes only **with police** or after police have cleared it.
4. Afterwards: B steps 4–5.

### L. You find a device in the home (tracker, camera, microphone)
1. **Don't touch it, don't talk about it in that room.**
2. Leave normally. Call your security service or police **from elsewhere**.
3. Photograph it only if you can do so without moving it.
4. Professional sweep of the whole home before using sensitive rooms again .
5. Review who had access (contractors, cleaners, guests) with your security service.

### M. Drone over your property
1. Go inside. Close curtains.
2. **Film it** if safe, and note time, direction and duration.
3. Report to police. **Never try to bring it down or interfere with it** — leave that to authorities.

### N. Media at the door
1. Don't open. "Please contact my press office."
2. Keep children inside and away from windows.
3. Tell your press office. Repeated doorstepping → legal or press-council action.

---

## 29. Household Fridge Card

Print this for the household and trusted staff. **Never write codes, the safe-room location or alarm details on it.**

```text
HOME RULES — KEEP NEAR THE DOOR

THE DOOR
- Never open to unexpected visitors. Talk through the intercom.
- Children never answer the door.
- "Police" or "repair" not expected? Call 112/117 or the company's
  official number to confirm before doing anything.
- Deliveries: not accepted here.

EVERY NIGHT
Doors locked · windows closed (not tilted) · gate + garage closed ·
alarm on NIGHT · phones charging in bedrooms · bins in.

IF SOMEONE IS TRYING TO GET IN / IS INSIDE
Don't investigate. Go to the agreed room. Lock it. Press panic.
Call the emergency number and STAY ON THE LINE.
Come out only when the operator says police are there.

FIRE
Get out. Stay out. Call the fire service.

ARMED POLICE AT THE DOOR
Hands visible and empty. Follow commands. Stay calm.

SOMETHING ODD? (person watching, strange car, object you don't know)
Don't confront. Note time + description. Tell [security contact].

NUMBERS
Emergency: ______   Police (local): ______   Fire: ______
Security contact: ______   Family 1: ______   Family 2: ______
```

---

<div align="center">

**Author / Gresa Hisa**

</div>
