# MAC Spoofing

Changing your NIC's MAC address to impersonate another device, bypass MAC-based
access control, or stop being tracked by it. Distinct from MAC *flooding*
(overwhelming a switch's CAM table) — that's in **MAC Flooding & Layer-2 Attacks**.

**For learning and authorised testing only — systems you own or have written permission to test.**

Contents: how it works · lab setup · changing the MAC · persistence · bypassing
filtering · walkthrough · detection & defense · advanced.

---

## How it works

A frame carries a source MAC that the OS sets — the NIC does not enforce its
burned-in value, and nothing on the wire authenticates it. So "your" MAC is just a
field you control.

```text
  00:1A:2B : 3C:4D:5E
  └──┬───┘   └──┬───┘
   OUI        NIC-specific (24 bits)
 (vendor, 24 bits)

First octet, low two bits:
  bit 0  I/G : 0 = unicast (keep this)      1 = multicast
  bit 1  U/L : 0 = globally administered    1 = locally administered
```

A first octet of `x2 / x6 / xA / xE` (e.g. `02:…`, `DA:…`) sets the U/L bit =
"locally administered". OS privacy-random MACs set this, and monitoring can flag
it — so cloning a **real vendor OUI** looks more natural than a fully random MAC.

```bash
cat /sys/class/net/eth0/address     # current MAC
sudo ethtool -P eth0                 # permanent (burned-in) MAC
macchanger -s eth0                   # both at once
```

## Lab setup

```text
Attacker (Kali)   eth0 / wlan0   192.168.56.10
Target network    lab AP or switch with a MAC allow-list
Authorised client 192.168.56.20  (a device you own, already on the allow-list)
```

## Changing the MAC

**macchanger** (interface must be down):

```bash
sudo ip link set eth0 down
sudo macchanger -a eth0      # random MAC, SAME vendor OUI (blends in best)
sudo macchanger -A eth0      # random MAC, random valid vendor OUI
sudo macchanger -e eth0      # keep vendor bytes, randomise only NIC bytes
sudo macchanger -m 00:11:22:33:44:55 eth0   # specific MAC
sudo macchanger -p eth0      # restore burned-in MAC
sudo ip link set eth0 up
macchanger -s eth0           # verify
macchanger -l | grep -i intel   # pick a vendor to impersonate
```

**Manual** (no macchanger):

```bash
sudo ip link set dev eth0 down
sudo ip link set dev eth0 address 00:11:22:33:44:55
sudo ip link set dev eth0 up
```

**Other OSes:**

```powershell
Set-NetAdapter -Name "Wi-Fi" -MacAddress "001122334455"   # Windows (driver permitting)
```
```bash
sudo ifconfig en0 ether 00:11:22:33:44:55                  # macOS (disassociate Wi-Fi first)
```

## Persistence (survive reboots)

**NetworkManager** — values: `random`, `stable` (per-SSID), `permanent`,
`preserve`, or explicit:

```bash
nmcli connection modify "<conn>" 802-11-wireless.cloned-mac-address random
nmcli connection modify "<conn>" 802-3-ethernet.cloned-mac-address stable
```

**systemd-networkd** `/etc/systemd/network/10-eth0.link` → `[Link] MACAddress=…`,
`MACAddressPolicy=none|random|persistent`.
**Netplan** → `macaddress:` under the interface. **Debian ifupdown** →
`hwaddress ether …`. **udev** (earliest) →

```bash
# /etc/udev/rules.d/75-mac-spoof.rules
ACTION=="add", SUBSYSTEM=="net", NAME=="eth0", RUN+="/sbin/ip link set dev eth0 address 00:11:22:33:44:55"
```

## Bypassing a MAC allow-list

```bash
sudo arp-scan --localnet          # wired: MAC + vendor of live hosts
sudo airodump-ng wlan0mon         # Wi-Fi: associated clients + MACs
```

Then clone an authorised MAC — ideally one that has just left, or deauth it first
on Wi-Fi so you don't collide with a live device.

---

## Walkthrough — get onto a MAC-filtered lab network

**1. Confirm you're blocked with your real MAC:**

```bash
$ sudo dhclient -v eth0
DHCPDISCOVER on eth0 ...
DHCPDISCOVER on eth0 ...            # no offer — the allow-list dropped you
```

**2. Find an allowed client:**

```bash
$ sudo arp-scan --localnet
192.168.56.20   b8:27:eb:1a:2b:3c   Raspberry Pi Foundation
192.168.56.1    00:1a:2b:aa:bb:cc   Cisco Systems
```

**3. Clone the allowed MAC (match its vendor so fingerprinting lines up):**

```bash
$ sudo ip link set eth0 down
$ sudo macchanger -m b8:27:eb:1a:2b:3c eth0
Current MAC:   dc:a6:32:11:22:33 (unknown)
Faked MAC:     b8:27:eb:1a:2b:3c (Raspberry Pi Foundation)
$ sudo ip link set eth0 up
```

**4. Request a lease again:**

```bash
$ sudo dhclient -v eth0
DHCPDISCOVER on eth0 ...
DHCPOFFER of 192.168.56.21 from 192.168.56.1
DHCPACK of 192.168.56.21            # in — you inherited the allowed MAC's access
```

> Collision warning: if the real `.20` is still online you'll both fight for the
> MAC. Clone a device that's off, or deauth it (Wi-Fi) first — see **Wireless**.

---

## Detection & defense (blue team)

```text
802.1X / EAP-TLS   authenticate the DEVICE by certificate, not MAC -> spoofing gains nothing
Port security      sticky MAC + maximum N + violation shutdown
DHCP snooping+DAI  bind MAC/IP/port; drop forged bindings
NAC posture        device health/cert, not just MAC
Monitoring         duplicate MACs, OUI/hostname/DHCP-fingerprint mismatch, known MAC on a new port
Wireless           802.11w (PMF) blunts deauth-then-clone; prefer WPA2/3-Enterprise over MAC lists
```

Cisco port-security + auto-recovery:

```text
switchport port-security
switchport port-security maximum 2
switchport port-security mac-address sticky
switchport port-security violation shutdown
errdisable recovery cause psecure-violation
errdisable recovery interval 300
```

What a defender sees when you clone `.20`: the same MAC suddenly on a new switch
port, or a second device answering for it (duplicate-MAC alert). **MAC
allow-listing is inventory, not authentication.**

---

# Advanced

## Beat the "locally-administered" tell

```bash
sudo macchanger -a eth0     # same-vendor OUI, globally-administered-looking
macchanger -s eth0          # first octet must be even (unicast) and not x2/x6/xA/xE
```

## Fingerprint-match, not just the MAC

NAC often correlates MAC + DHCP fingerprint + hostname + TLS/JA3 (Fingerbank).
Match the rest:

```bash
sudo hostnamectl set-hostname <victim-hostname>     # DHCP option 12
# /etc/dhcp/dhclient.conf:
#   send host-name "<victim-hostname>";
#   send dhcp-parameter-request-list 1,3,6,15,31,33,43,44;   # option-55 fingerprint of that device class
```

## Troubleshooting

```text
SIOCSIFHWADDR: Device or resource busy  -> interface up / service holding it:
                                           ip link set down; stop NetworkManager; rfkill unblock wifi
Reverts after a few seconds             -> NetworkManager reset it; set cloned-mac in NM instead
No effect on Wi-Fi                       -> chipset/driver refuses spoofing; try another adapter
Inside a VM                              -> set the MAC on the virtual NIC in the hypervisor
```

## Detecting spoofing on *your* network

```bash
sudo arp-scan --localnet | sort -k2   # two IPs sharing a MAC? OUI not matching the device type?
```

OS privacy randomisation (iOS/Android "Private Wi-Fi Address", Windows "random
hardware addresses") is legitimate — don't treat every locally-administered MAC as
an attack.

### Cheat sheet

```bash
sudo ip link set eth0 down; sudo macchanger -a eth0; sudo ip link set eth0 up
macchanger -s eth0        # show     |  sudo macchanger -p eth0   # restore
sudo ethtool -P eth0      # burned-in MAC
nmcli con mod "<conn>" 802-11-wireless.cloned-mac-address random
```

> CAM flooding / VLAN hopping / DHCP starvation / STP → **MAC Flooding & Layer-2
> Attacks**. Basic macchanger + MITM tooling → **Linux Networking**.

---

<div align="center">

**Author | Gresa Hisa**

</div>
