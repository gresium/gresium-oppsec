# UFW Firewall (Kali / Debian / Ubuntu)

UFW ("Uncomplicated Firewall") is a friendly front-end to iptables/nftables for
host-based firewalling.

---

## Install & enable

```bash
sudo apt update && sudo apt install ufw -y
sudo ufw enable                  # turn on (and on boot)
sudo ufw status verbose          # state + default policies
sudo ufw status numbered         # rules with index numbers
sudo ufw disable                 # turn off
```

## Default policies (recommended baseline)

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw default deny routed     # if the host isn't a router
```

## Allow / deny

```bash
sudo ufw allow ssh               # by service name
sudo ufw allow 22/tcp            # by port/protocol
sudo ufw allow http              # port 80
sudo ufw allow https             # port 443
sudo ufw deny 23                 # block telnet
sudo ufw allow 1000:2000/tcp     # a port range
sudo ufw reject 25               # reject (sends a response) vs deny (drops silently)
```

## By source, destination & interface

```bash
sudo ufw allow from 192.168.1.50                      # one host, any port
sudo ufw allow from 192.168.1.0/24 to any port 22     # SSH only from your LAN
sudo ufw deny from 203.0.113.10                       # block an IP
sudo ufw allow in on eth0 to any port 80              # only on a given interface
sudo ufw allow from 192.168.1.0/24 to any port 3306 proto tcp   # DB from LAN only
```

## Rate limiting (brute-force protection)

```bash
sudo ufw limit ssh               # deny if an IP makes 6+ connections in 30s
sudo ufw limit 22/tcp
```

## Application profiles

```bash
sudo ufw app list                # installed profiles (Apache, OpenSSH, Nginx…)
sudo ufw app info 'Nginx Full'   # what a profile opens
sudo ufw allow 'Nginx Full'      # allow by profile
```

## Delete, insert & reset

```bash
sudo ufw status numbered         # find the rule number
sudo ufw delete 3                # delete rule #3
sudo ufw delete allow http       # or delete by the original rule
sudo ufw insert 1 deny from 203.0.113.10   # insert at a position (order matters)
sudo ufw reset                   # wipe all rules
```

## Logging

```bash
sudo ufw logging on
sudo ufw logging medium          # off | low | medium | high | full
sudo tail -f /var/log/ufw.log    # watch blocked/allowed traffic live
grep 'UFW BLOCK' /var/log/ufw.log | tail
```

## Advanced (raw rules)

```bash
# NAT / port forwarding goes in /etc/ufw/before.rules (above the *filter section),
# and forwarding must be enabled in /etc/default/ufw (DEFAULT_FORWARD_POLICY)
# and /etc/ufw/sysctl.conf (net/ipv4/ip_forward=1).
sudo nano /etc/ufw/before.rules
sudo ufw reload                  # apply changes
```

---

## Worked example — a web server

Allow SSH for management and HTTP/HTTPS for the site, block the rest inbound:

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow ssh
sudo ufw allow http
sudo ufw allow https
sudo ufw limit ssh               # throttle SSH brute force
sudo ufw enable
sudo ufw status verbose
```

Expected status:

```
Status: active

To                Action      From
22/tcp            LIMIT       Anywhere
80/tcp            ALLOW       Anywhere
443/tcp           ALLOW       Anywhere
```

> UFW is a host firewall (protects one machine). For network-wide filtering you'd
> use the router/firewall appliance or raw nftables/iptables.

---

## Raw iptables quick reference

```bash
sudo iptables -L -n -v --line-numbers        # list rules with numbers
sudo iptables -P INPUT DROP                   # default-drop inbound
sudo iptables -A INPUT -i lo -j ACCEPT        # allow loopback
sudo iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 22 -j ACCEPT        # allow SSH
sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT        # allow HTTP
sudo iptables -A INPUT -s 203.0.113.10 -j DROP            # block an IP
sudo iptables -D INPUT 3                      # delete rule #3
# rate-limit SSH (basic brute-force slow-down)
sudo iptables -A INPUT -p tcp --dport 22 -m conntrack --ctstate NEW \
  -m recent --set
sudo iptables -A INPUT -p tcp --dport 22 -m conntrack --ctstate NEW \
  -m recent --update --seconds 60 --hitcount 5 -j DROP
# persist rules
sudo apt install iptables-persistent ; sudo netfilter-persistent save
```

## nftables quick reference

```bash
sudo nft list ruleset                         # show everything
sudo nft add table inet filter
sudo nft add chain inet filter input '{ type filter hook input priority 0; policy drop; }'
sudo nft add rule inet filter input tcp dport {22,80,443} accept
sudo nft add rule inet filter input ct state established,related accept
```

## fail2ban (auto-ban brute force)

```bash
sudo apt install fail2ban -y
sudo cp /etc/fail2ban/jail.conf /etc/fail2ban/jail.local   # edit the .local
# minimal /etc/fail2ban/jail.local jail:
#   [sshd]
#   enabled = true
#   maxretry = 5
#   bantime = 1h
sudo systemctl restart fail2ban
sudo fail2ban-client status                   # list jails
sudo fail2ban-client status sshd              # banned IPs for a jail
sudo fail2ban-client set sshd unbanip 1.2.3.4 # unban
```

---

# Advanced

## nftables sets & maps (scales better than one rule per IP)

```bash
# a named set of blocked IPs you can add/remove without reloading
sudo nft add table inet f
sudo nft add set inet f blocklist '{ type ipv4_addr; flags interval; }'
sudo nft add rule inet f input ip saddr @blocklist drop
sudo nft add element inet f blocklist '{ 203.0.113.0/24, 198.51.100.7 }'
# port-to-action map
sudo nft add rule inet f input tcp dport vmap { 22 : accept, 80 : accept, 23 : drop }
```

## Egress filtering (stop C2 / exfil leaving)

```bash
# default-deny OUTBOUND, allow only what the host needs (breaks most reverse shells)
sudo ufw default deny outgoing
sudo ufw allow out 53 ; sudo ufw allow out 80 ; sudo ufw allow out 443
sudo ufw allow out to 10.0.0.0/8                 # internal services
# iptables equivalent, allow only established replies inbound + specific egress
sudo iptables -P OUTPUT DROP
sudo iptables -A OUTPUT -m state --state ESTABLISHED,RELATED -j ACCEPT
sudo iptables -A OUTPUT -p tcp -m multiport --dports 53,80,443 -j ACCEPT
```

## Rate limiting & connection tuning (iptables)

```bash
# SYN-flood dampening
sudo iptables -A INPUT -p tcp --syn -m limit --limit 20/s --limit-burst 40 -j ACCEPT
sudo iptables -A INPUT -p tcp --syn -j DROP
# per-IP concurrent connection cap
sudo iptables -A INPUT -p tcp --dport 443 -m connlimit --connlimit-above 50 -j REJECT
# kernel hardening
sudo sysctl -w net.ipv4.tcp_syncookies=1
sudo sysctl -w net.ipv4.conf.all.rp_filter=1
```

## Port knocking (hide SSH until a knock sequence)

```bash
sudo apt install knockd
# /etc/knockd.conf: openSSH sequence 7000,8000,9000 -> adds an allow rule; closeSSH reverses it
knock HOST 7000 8000 9000 && ssh user@HOST          # client
```

## GeoIP blocking (nftables)

```bash
# with the geoip/xt_geoip module or an nft set built from an IP-country feed,
# drop or allow by country set — useful to shrink the attack surface on exposed services.
```

## Logging & detection

```bash
sudo ufw logging high
sudo iptables -A INPUT -j LOG --log-prefix "FW-DROP: " --log-level 4    # log before a final DROP
# ship /var/log/ufw.log or kern.log to your SIEM (rsyslog/journald -> Loki/ELK/Wazuh)
sudo grep 'FW-DROP' /var/log/kern.log | awk '{print $NF}' | sort | uniq -c | sort -rn
```

---

<div align="center">

**Author / Gresa Hisa**

</div>
