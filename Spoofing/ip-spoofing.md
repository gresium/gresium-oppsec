# IP Spoofing

Forging the **source IP** in packets you send. IP has no source authentication, so
you can claim to be another address — but replies go to the *spoofed* IP, not you,
so most uses are "blind" unless you're on-path.

**For learning and authorised testing only — systems you own or have written permission to test.**

Contents: how it works · lab setup · crafting · uses · walkthrough (idle scan) ·
reflection theory · detection & defense · advanced.

---

## How it works

```text
You write any value into the IP source field. The target replies to THAT address.
TCP needs the SYN-ACK's sequence number to continue — it goes to the spoofed IP,
not to you -> you can't complete a TCP session blind. UDP has no handshake, which
is exactly why reflection/amplification uses UDP services.
```

So spoofing splits into:
- **Blind** (off-path): floods, reflection, idle scan — you never see the reply.
- **On-path**: you're in the middle (see **ARP Spoofing**) and *can* see replies → full session hijack.

## Lab setup

```text
Attacker   192.168.56.10
Target     192.168.56.20
Zombie     192.168.56.30   (an idle host with a predictable IP-ID — for the walkthrough)
```

## Crafting spoofed packets

```bash
# hping3
sudo hping3 -a 10.0.0.99 -S -p 80 192.168.56.20      # SYN from a forged source (-a/--spoof)
sudo hping3 --rand-source -S -p 80 192.168.56.20      # random source per packet

# nping (nmap suite)
sudo nping --tcp -S 10.0.0.99 -p 80 192.168.56.20

# scapy — full control
sudo python3 -c "from scapy.all import *; send(IP(src='10.0.0.99',dst='192.168.56.20')/TCP(dport=80,flags='S'))"
```

## Where it's actually used

- **Blind SYN flood** — hide the origin when stress-testing your own host. See **DoS / Stress Testing**.
- **Idle (zombie) scan** — the target only ever sees a third-party IP (walkthrough below). See **Nmap** `-sI`.
- **Reflection / amplification** — spoof the victim's IP to a UDP service so the big reply floods them. Here for recognition/defense, not as a recipe to aim at others.
- **IP-trust bypass** — legacy services that trust a source IP/subnet (rare).

---

## Walkthrough — idle (zombie) scan: scan a target that never sees you

The idle scan is fully blind: the target's logs show only the *zombie's* IP.

**1. Find a zombie with an incremental IP-ID:**

```bash
$ sudo nmap -O -v 192.168.56.30 | grep -i "ip id"
IP ID Sequence Generation: Incremental            # good zombie
# or screen a subnet:
$ sudo nmap --script ipidseq 192.168.56.0/24
```

**2. Run the scan through the zombie:**

```bash
$ sudo nmap -Pn -sI 192.168.56.30 192.168.56.20
Idle scan using zombie 192.168.56.30 (incremental IP ID)
PORT    STATE  SERVICE
22/tcp  open   ssh
80/tcp  open   http
445/tcp closed microsoft-ds
```

**3. Target's perspective** — its connection log shows probes from `192.168.56.30`
(the zombie), never from the attacker. Nmap infers open/closed by watching the
zombie's IP-ID step by +1 (port open) or not (closed), using spoofed SYNs.

Defense takeaway: predictable IP-ID sequences are the enabler — modern stacks
randomise IP-ID, which breaks this.

---

## Reflection / amplification — theory (defensive)

```text
You -> (spoofed src = victim) -> open UDP service -> big reply -> VICTIM
Amplification = reply size / request size.

Worst reflectors (know them to close them on YOUR edge):
  memcached ~10,000-50,000x   NTP monlist ~500x   DNS ANY ~50x   CLDAP ~50x   SSDP ~30x
```

Don't point these at anything you don't own — this section is for recognising and
shutting down your own exposure.

## Detection & defense (blue team)

```text
BCP38/84 filtering  edges drop packets whose source isn't from that network (kills most spoofing)
uRPF                drop packets arriving where there's no return route to the source (strict/loose)
rp_filter           the Linux uRPF equivalent
SYN cookies         survive blind SYN floods without holding state
No IP-based auth     authenticate properly; never trust a source IP for anything sensitive
Close amplifiers     no open DNS/NTP resolvers; disable NTP monlist; firewall memcached UDP (11211)
```

Linux host hardening:

```bash
sudo sysctl -w net.ipv4.conf.all.rp_filter=1
sudo sysctl -w net.ipv4.tcp_syncookies=1
# persist in /etc/sysctl.conf
```

Test whether *your* network even allows egress spoofing: the CAIDA **Spoofer**
project measures exactly that from inside a network.

---

# Advanced

## Why blind spoofing can't complete TCP (and when it can)

The three-way handshake needs the server's initial sequence number, sent to the
spoofed source. Off-path you'd have to *guess* it (historically feasible with
predictable ISNs — the Mitnick attack; modern stacks randomise ISNs). On-path you
just read it → full **TCP session hijack** (inject data into an established
session), which is really an ARP/MITM capability — see **ARP Spoofing**.

## Idle scan internals

```text
1. Probe zombie, note its IP-ID (say 1000).
2. Send SYN to target with source spoofed as the zombie.
3. If target port OPEN -> SYN-ACK to zombie -> zombie RSTs -> its IP-ID increments to 1001.
   If CLOSED -> target sends RST to zombie -> no increment.
4. Re-probe zombie's IP-ID: +2 since start = open, +1 = closed.
```

> SYN-flood resilience testing of your own host → **DoS / Stress Testing**. The
> idle scan command reference → **Nmap**. On-path hijack → **ARP Spoofing**.

---

<div align="center">

**Author | Gresa Hisa**

</div>
