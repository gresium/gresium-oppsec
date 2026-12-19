# System Information & Local Enumeration

Commands to learn about a Linux machine — OS, hardware, disks, network, processes
and users — plus the local-enumeration checks you run after landing on a box
(privilege-escalation recon).

**Local enumeration is for your own machines or authorised engagements.**

---

## OS & kernel

```bash
uname -a                     # kernel, hostname, architecture — all on one line
cat /etc/os-release          # distro name and version
lsb_release -a               # distro info
hostnamectl                  # hostname + OS + kernel
cat /proc/version            # kernel build details
uptime                       # uptime + load average
arch                         # CPU architecture
```

## CPU & hardware

```bash
lscpu                        # CPU architecture, cores, flags
cat /proc/cpuinfo            # detailed per-core info
lspci                        # PCI devices (GPU, NIC)
lspci -v                     # verbose, with drivers
lsusb                        # USB devices
lshw -short                  # hardware tree (sudo for detail)
sudo dmidecode               # hardware/BIOS info
hwinfo --short               # concise hardware report
inxi -Fxz                    # tidy full system+hardware summary
```

## Memory

```bash
free -h                      # memory usage, human-readable
cat /proc/meminfo            # detailed stats
vmstat 1                     # live memory/CPU/IO (every 1s)
```

## Disks & filesystems

```bash
df -h                        # disk space per mount
du -sh /path                 # size of a directory
lsblk                        # block devices + partitions (tree)
sudo fdisk -l                # partition tables
blkid                        # UUIDs + filesystem types
mount                        # mounted filesystems
cat /etc/fstab               # what mounts at boot (can reveal shares/creds)
findmnt                      # mounted filesystems (tree)
```

## Network (local view)

```bash
ip a                         # interfaces + IPs
ip route show                # routing table
ss -tulnp                    # listening ports + processes
cat /etc/hosts               # static host entries
cat /etc/resolv.conf         # DNS servers
arp -a                       # ARP cache (other hosts seen)
```

## Processes & services

```bash
ps aux                       # every process
ps aux --sort=-%mem | head   # top memory users
top                          # live monitor
htop                         # friendlier live monitor
systemctl list-units --type=service --state=running   # running services
sudo ss -tulnp               # which service owns which port
```

## Users & sessions

```bash
whoami                       # current user
id                           # UID, GID, groups
who / w                      # who's logged in
last -a                      # login history
cat /etc/passwd              # local accounts
sudo cat /etc/shadow         # password hashes (root only)
cat /etc/group               # groups
getent passwd                # accounts incl. network sources
```

---

## Local privilege-escalation recon

Quick manual checks after you land on a Linux box:

```bash
sudo -l                                      # what you can run as sudo (huge if misconfigured)
find / -perm -4000 -type f 2>/dev/null       # SUID binaries (check against GTFOBins)
find / -perm -2000 -type f 2>/dev/null       # SGID binaries
getcap -r / 2>/dev/null                      # file capabilities
cat /etc/crontab; ls -la /etc/cron.*         # scheduled jobs (writable scripts?)
find / -writable -type d 2>/dev/null         # world-writable directories
find / -writable -type f 2>/dev/null | grep -v /proc   # writable files
env; cat ~/.bashrc; history                  # env vars / history (creds?)
ls -la /home/*; cat ~/.ssh/* 2>/dev/null     # SSH keys, configs
```

**Automated enumeration (run one after manual checks):**
```bash
./linpeas.sh                 # the standard Linux privesc scanner
./lse.sh -l1                 # linux-smart-enumeration
python3 linenum.py           # LinEnum
```

**Kernel / software exploit lookup:**
```bash
uname -r                                     # kernel version
searchsploit linux kernel 5.4                # local exploit DB lookup
searchsploit -m 12345                        # copy an exploit locally
```
> Match SUID binaries and sudo entries against **[GTFOBins](https://gtfobins.github.io)**.

## Credential hunting

```bash
grep -rniE "password|passwd|secret|api[_-]?key|token" /var/www /etc /home 2>/dev/null
find / -name "*.conf" -o -name "*.config" -o -name "*.env" 2>/dev/null
cat ~/.bash_history ~/.mysql_history 2>/dev/null
find / -name "id_rsa" -o -name "*.pem" 2>/dev/null       # SSH / TLS keys
find / -name "*.kdbx" 2>/dev/null                         # KeePass databases
cat /var/www/html/wp-config.php 2>/dev/null               # web app DB creds
```

## Live process / cron spying

```bash
./pspy64                     # watch processes & cron run in real time (no root needed)
watch -n1 'ps -eo pid,user,cmd --sort=start_time | tail'
```

## Interesting privesc vectors to check

```bash
# writable PATH dirs, docker/lxd group, NFS no_root_squash, SUID GTFOBins
id | grep -E "docker|lxd"                     # group membership -> often root
cat /etc/exports 2>/dev/null                  # no_root_squash = privesc via NFS
grep -r "NOPASSWD" /etc/sudoers /etc/sudoers.d 2>/dev/null
ls -la /etc/cron* /var/spool/cron 2>/dev/null
```

## Windows local enumeration (red team)

```cmd
whoami /all                                   :: user, groups, privileges
systeminfo                                    :: OS, patches, architecture
ipconfig /all & route print & arp -a          :: network
net user & net localgroup administrators      :: accounts
netstat -ano & tasklist /v                    :: ports & processes
cmdkey /list                                  :: saved credentials
reg query HKLM /f password /t REG_SZ /s       :: registry creds
```
```powershell
# PowerShell equivalents / tools
Get-LocalUser ; Get-LocalGroupMember Administrators
.\winPEASx64.exe                              # automated Windows privesc scan
# token privileges like SeImpersonate -> PrintSpoofer / GodPotato
```
> Match findings against **GTFOBins** (Linux) and **LOLBAS** (Windows).

---

# Advanced

## Am I in a container / VM?

```bash
cat /proc/1/cgroup | grep -qE 'docker|lxc|kubepods' && echo "container"
ls -la /.dockerenv 2>/dev/null                       # docker marker
systemd-detect-virt                                  # kvm/vmware/docker/none
cat /proc/self/status | grep CapEff                  # effective capabilities (container caps)
env | grep -i KUBERNETES                             # inside k8s?
```

## Cloud metadata (if it's a cloud instance)

```bash
# IMDS — creds, user-data, roles (huge for lateral movement into cloud)
curl -s http://169.254.169.254/latest/meta-data/                      # AWS (IMDSv1)
TOKEN=$(curl -s -X PUT http://169.254.169.254/latest/api/token -H "X-aws-ec2-metadata-token-ttl-seconds: 60")
curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/iam/security-credentials/   # IMDSv2
curl -s -H "Metadata-Flavor: Google" http://169.254.169.254/computeMetadata/v1/instance/service-accounts/default/token   # GCP
curl -s -H "Metadata:true" "http://169.254.169.254/metadata/instance?api-version=2021-02-01"   # Azure
```

## Situational awareness after landing

```bash
# where can this box reach? (pivot planning)
cat /etc/hosts ; cat ~/.ssh/known_hosts ; cat ~/.ssh/config    # named internal hosts
ip neigh ; arp -a                                              # neighbours = more targets
for i in $(seq 1 254); do (ping -c1 -W1 10.0.0.$i >/dev/null && echo 10.0.0.$i up &); done   # sweep w/o nmap
ss -tunp                                                       # what this host talks to
crontab -l ; ls -la /etc/cron*                                 # jobs = timing + scripts
last -a ; w                                                    # who else is here
```

## Credential hunting (deeper)

```bash
# config files, keys, tokens, history across the box
grep -rniE "password|passwd|secret|api[_-]?key|token|BEGIN (RSA|OPENSSH)" \
  /var /home /opt /etc 2>/dev/null | grep -vE '\.(so|bin)$'
find / \( -name "*.kdbx" -o -name "id_rsa" -o -name "*.pem" -o -name ".env" \) 2>/dev/null
cat ~/.aws/credentials ~/.config/gcloud/* ~/.kube/config 2>/dev/null   # cloud/k8s creds
find / -name "*.bak" -o -name "*.old" 2>/dev/null | head
```

## Automated enumeration (run, then read the highlights)

```text
Linux:   linpeas.sh -a | lse.sh -l2 | pspy64 (live cron/procs) | linux-exploit-suggester
Windows: winPEASx64.exe | Seatbelt.exe -group=all | SharpHound (if domain-joined)
Containers: deepce.sh (container-specific escape checks)
```

## Quick triage one-liner

```bash
uname -a && cat /etc/os-release && id && ip -br a && sudo -l 2>/dev/null
```

---

<div align="center">

**Author / Gresa Hisa**

</div>
