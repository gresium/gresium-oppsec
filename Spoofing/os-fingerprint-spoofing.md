# OS Fingerprint Spoofing

Making a host look like a different operating system to scanners, IDS, NAC and web
servers — at the network-stack level (defeat `nmap -O` / p0f) and the application
level (User-Agent, TLS/JA3). Useful to evade profiling, and the basis of
OS-emulating honeypots.

**For learning and authorised testing only — systems you own or have written permission to test.**

Contents: how it works · lab setup · stack-level knobs · app-level · walkthrough ·
detection & defense · advanced.

---

## How it works

An OS "fingerprint" is the set of quirks in how a stack and its apps behave —
each OS/library has characteristic values.

```text
Active (nmap -O):   sends crafted probes, measures TCP/IP quirks:
                    initial TTL, TCP window size, TCP options + their ORDER, DF bit,
                    ICMP replies, TCP ISN randomness.
Passive (p0f):      reads the SYN packet + TLS Client Hello without probing.
Two layers:         L3/4 stack fingerprint  +  L7 fingerprint (HTTP headers, TLS/JA3).
```

Typical initial-TTL tells: **Windows = 128**, **Linux/macOS = 64**, some
network gear = 255. That one value alone often narrows the guess.

## Lab setup

```text
Scanner (Kali)  192.168.56.10   (nmap, p0f)
Your host       192.168.56.20   (the box you're disguising)
```

## Stack-level knobs (Linux)

```bash
# TTL — match the OS you're mimicking (128 = look like Windows)
sudo sysctl -w net.ipv4.ip_default_ttl=128
# or rewrite on egress regardless of the app:
sudo nft add rule ip mangle postrouting ip ttl set 128
sudo iptables -t mangle -A POSTROUTING -j TTL --ttl-set 128

# change the TCP options fingerprint (order/presence is what -O reads)
sudo sysctl -w net.ipv4.tcp_timestamps=0
sudo sysctl -w net.ipv4.tcp_sack=0
sudo sysctl -w net.ipv4.tcp_window_scaling=0

# clamp MSS / shape window
sudo iptables -t mangle -A POSTROUTING -p tcp --tcp-flags SYN,RST SYN -j TCPMSS --set-mss 1460
```

These shift individual features; `nmap -O` scores many together, so partial
changes *lower confidence* but a convincing full emulation needs a dedicated tool
(below).

## Tools

```text
honeyd        emulate arbitrary OS fingerprints for whole fake hosts (deception/honeypots)
OSfuscate     rewrite the stack fingerprint to mimic a chosen OS (older)
nft/iptables  TTL/MSS rewriting (above)
scapy/fragroute  craft packets with chosen options / fragmentation for IDS evasion
```

## Application-layer OS/browser spoofing

```bash
# HTTP User-Agent — what a server logs as your OS/browser
curl -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/..." https://target
# browser: devtools > Network conditions > User agent, or a UA-switch extension
```

- **TLS JA3/JA4** — the Client Hello (cipher list, extensions, curve order)
  identifies the client *library*. `python-requests` and Chrome look nothing
  alike. Blend bot traffic with a real browser using **curl-impersonate** or
  **utls** (Go) to reproduce Chrome's Client Hello and defeat JA3-based detection.
- **HTTP/2 + header-order** fingerprints (Akamai-style) do the same higher up.

---

## Walkthrough — make a Linux box read as "Windows" to nmap

**1. Baseline:**

```bash
attacker$ sudo nmap -O 192.168.56.20
Running: Linux 5.X
OS details: Linux 5.4 - 5.15
```

**2. Shift the obvious tells on the target:**

```bash
target$ sudo sysctl -w net.ipv4.ip_default_ttl=128
target$ sudo sysctl -w net.ipv4.tcp_timestamps=0
target$ sudo iptables -t mangle -A POSTROUTING -p tcp -j TCPMSS --set-mss 1460
```

**3. Re-scan:**

```bash
attacker$ sudo nmap -O 192.168.56.20
Aggressive OS guesses: Microsoft Windows 10 (88%), Linux 5.X (85%)
# nmap is now unsure — the easy tells point to Windows
```

A full, convincing disguise = honeyd or OSfuscate; sysctl/nft gets you a partial
match that already breaks confident fingerprinting.

## Detection & defense (blue team)

```text
Don't trust a fingerprint   it's a hint and forgeable — never gate access on OS detection alone
Correlate signals           stack TTL + JA3 + User-Agent + DHCP fingerprint + behaviour
Flag the mismatch           "Windows" UA with TTL 64 and JA3 = python-requests is itself a detection
Posture, not probing        NAC/EDR agents verify the device; passive fingerprints don't
Deception                   honeyd/honeypots use OS spoofing defensively to misdirect attackers
```

## Advanced

- **JA3/JA4 spoofing** with curl-impersonate / utls to make scripted traffic pass
  as Chrome — the modern bot-detection bypass.
- **IDS/IPS evasion via TTL + fragmentation** — craft packets that reach the host
  but expire at the inline sensor, or exploit reassembly differences. See the
  evasion section of **Nmap**.
- **Beating p0f (passive)** — match the SYN fingerprint (window, options, MSS) of
  the OS you're imitating, not just the TTL.
- Defenders hunt "impossible" combinations — keep every layer consistent or don't
  bother.

> OS detection + evasion flags → **Nmap**. NAC device fingerprinting (and matching
> hostname/DHCP option-55) → **MAC Spoofing**.

---

<div align="center">

**Author | Gresa Hisa**

</div>
