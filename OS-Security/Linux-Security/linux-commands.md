# Linux Commands

Replace placeholders such as `FILE`, `DIRECTORY`, `USER`, `PID`, and `SERVICE` before running commands. Some tools require installation. Use `sudo` when administrator privileges are required.

## Help & Command Discovery

| Command | Purpose |
| --- | --- |
| `man COMMAND` | Open a command’s manual. |
| `COMMAND --help` | Display usage information for commands supporting this option. |
| `apropos KEYWORD` | Search manual descriptions. |
| `command -v COMMAND` | Show how a command is resolved. |
| `type COMMAND` | Identify aliases, functions, built-ins, or executable files. |
| `history` | Display shell command history. |

## System Information

| Command | Purpose |
| --- | --- |
| `uname -a` | Display kernel and system information. |
| `uname -r` | Display the kernel release. |
| `cat /etc/os-release` | Display Linux distribution information. |
| `hostname` | Display the hostname. |
| `hostnamectl` | Display hostname and related system information on systemd systems. |
| `uptime` | Show uptime, user count, and load averages. |
| `last reboot` | Display recorded reboot history. |
| `date` | Display the current date and time. |
| `timedatectl` | Display time, timezone, and synchronization status on systemd systems. |
| `procinfo` | Display system statistics from `/proc`, if installed. |

## Hardware & Memory

| Command | Purpose |
| --- | --- |
| `lscpu` | Display CPU architecture and topology. |
| `cat /proc/cpuinfo` | Display kernel-provided CPU details. |
| `cat /proc/meminfo` | Display detailed memory statistics. |
| `free -h` | Display memory and swap usage in readable units. |
| `free -m` | Display memory and swap usage in mebibytes. |
| `lspci` | List PCI devices. |
| `lsusb` | List USB devices. |
| `lshw` | Display detailed hardware configuration. |
| `lshw -short` | Display a hardware summary. |
| `lshw -C memory` | Display memory hardware information. |
| `lshw -class disk` | Display disk hardware information. |
| `hwinfo` | Display detailed hardware information. |
| `hwinfo --disk` | Display disk details. |
| `inxi -Fxz` | Display a detailed system summary with some sensitive fields filtered. |
| `cpuid` | Display CPU identification information on supported processors. |
| `dmidecode` | Read firmware-reported hardware information. |
| `sudo dmidecode -t memory` | Display firmware-reported RAM details. |
| `sudo dmidecode -t processor` | Display firmware-reported processor details. |
| `biosdecode` | Decode available BIOS data structures. |
| `sensors` | Display available hardware sensor readings. |

## Performance Monitoring

| Command | Purpose |
| --- | --- |
| `top` | Monitor processes and system resource usage interactively. |
| `htop` | Use an interactive process viewer. |
| `vmstat 1` | Report system activity every second. |
| `iostat -xz 1` | Report extended disk I/O statistics every second. |
| `mpstat -P ALL 1` | Report per-CPU activity every second. |
| `sar` | Report system activity; historical data requires configured collection. |
| `pidstat -urd 1` | Report task CPU, memory, and I/O statistics every second. |
| `watch -n 2 'df -h'` | Repeat a command every two seconds. |

## Files & Directories

| Command | Purpose |
| --- | --- |
| `pwd` | Display the current directory. |
| `ls -lah` | List all entries with details and readable sizes. |
| `cd DIRECTORY` | Change directory. |
| `cd ..` | Move to the parent directory. |
| `mkdir -p DIRECTORY` | Create a directory and missing parent directories. |
| `touch FILE` | Create an empty file or update its timestamps. |
| `cp FILE DESTINATION` | Copy a file. |
| `cp -a DIRECTORY DESTINATION` | Copy a directory while preserving supported attributes. |
| `mv SOURCE DESTINATION` | Move or rename a file or directory. |
| `rm -i FILE` | Delete a file after confirmation. |
| `rmdir DIRECTORY` | Remove an empty directory. |
| `ln -s TARGET LINK` | Create a symbolic link. |
| `file FILE` | Identify a file’s type. |
| `stat FILE` | Display file metadata. |
| `readlink -f FILE` | Resolve a path, including symbolic links. |

## Reading & Searching

| Command | Purpose |
| --- | --- |
| `cat FILE` | Print a file’s contents. |
| `less FILE` | Read a file interactively. |
| `head -n 20 FILE` | Display the first 20 lines. |
| `tail -n 20 FILE` | Display the last 20 lines. |
| `tail -f FILE` | Follow appended file content. |
| `grep -n 'PATTERN' FILE` | Find matching lines and display line numbers. |
| `grep -Ri 'PATTERN' DIRECTORY` | Search recursively, ignoring case. |
| `rg 'PATTERN' DIRECTORY` | Search file contents using ripgrep. |
| `rg --files DIRECTORY` | List files using ripgrep’s filtering rules. |
| `find DIRECTORY -type f -name '*.log'` | Find files whose names end in `.log`. |
| `find DIRECTORY -type f -size +100M` | Find files larger than 100 MiB. |
| `wc -l FILE` | Count newline characters. |
| `sort FILE` | Sort lines. |
| `sort FILE \| uniq -c` | Count occurrences of identical lines after sorting. |
| `cut -d ':' -f 1 /etc/passwd` | Extract the first colon-separated field. |
| `diff -u FILE1 FILE2` | Compare text files. |
| `tee FILE` | Write standard input to a file and standard output. |

## Disks & Filesystems

| Command | Purpose |
| --- | --- |
| `lsblk -f` | List block devices with filesystem information. |
| `df -h` | Display filesystem space usage. |
| `df -i` | Display inode usage. |
| `du -sh DIRECTORY` | Display a directory’s total disk usage. |
| `du -h --max-depth=1 DIRECTORY` | Display disk usage for a directory and its immediate subdirectories. |
| `fdisk -l` | List disks and partition tables. |
| `parted -l` | List partition layouts. |
| `blkid` | Display filesystem types, UUIDs, and labels. |
| `findmnt` | Display mounted filesystems. |
| `mount` | List mounts when run without arguments. |
| `sudo mount /dev/DEVICE /mnt` | Mount a filesystem at an existing mount point. |
| `sudo umount /mnt` | Unmount a filesystem. |
| `pydf` | Display filesystem space usage with color formatting. |
| `sudo cfdisk /dev/DEVICE` | Open an interactive partition editor. |

Partition changes can destroy data. Confirm the target device before saving changes in a partition editor.

## Users & Permissions

| Command | Purpose |
| --- | --- |
| `whoami` | Display the effective username. |
| `id` | Display user and group IDs and memberships. |
| `groups` | Display current user group memberships. |
| `who` | List logged-in users. |
| `w` | Show logged-in users and their activity. |
| `last` | Display recorded login history. |
| `finger USER` | Display available user information, if installed. |
| `sudo COMMAND` | Run a command with privileges permitted by sudo policy. |
| `sudo -l` | List permitted sudo commands. |
| `passwd` | Change the current user’s password. |
| `chmod u+x FILE` | Add execute permission for the file owner. |
| `chmod 640 FILE` | Grant owner read/write and group read access. |
| `sudo chown USER:GROUP FILE` | Change file ownership. |
| `getfacl FILE` | Display access control lists. |
| `umask` | Display the current file-creation permission mask. |
| `sudo usermod -aG GROUP USER` | Add a user to a supplementary group. |
| `sudo usermod -e 2050-07-12 USER` | Set an account expiration date. |
| `sudo usermod -l NEWNAME OLDNAME` | Rename a login; does not automatically rename its home directory. |

## Processes & Jobs

| Command | Purpose |
| --- | --- |
| `ps` | Display processes selected for the current session. |
| `ps aux` | List processes across the system. |
| `ps auxww` | List processes with unrestricted output width. |
| `pgrep -af PATTERN` | Find matching processes and show full command lines. |
| `pstree -p` | Display processes as a tree with PIDs. |
| `lsof` | List open files and associated processes. |
| `lsof -i :8080` | Show processes using port 8080. |
| `kill PID` | Request process termination with SIGTERM. |
| `kill -9 PID` | Force termination with SIGKILL; prevents graceful cleanup. |
| `pkill processname` | Send SIGTERM to processes matching a name pattern. |
| `jobs` | List jobs managed by the current shell. |
| `bg %1` | Resume shell job 1 in the background. |
| `fg %1` | Bring shell job 1 to the foreground. |
| `nohup COMMAND > output.log 2>&1 &` | Start a command that ignores hangup signals, with output redirected. |

## Services & Logs

These commands require systemd unless otherwise stated.

| Command | Purpose |
| --- | --- |
| `systemctl status SERVICE` | Display a service’s status. |
| `systemctl --failed` | List failed units. |
| `systemctl list-units --type=service` | List loaded service units. |
| `sudo systemctl start SERVICE` | Start a service. |
| `sudo systemctl stop SERVICE` | Stop a service. |
| `sudo systemctl restart SERVICE` | Restart a service. |
| `sudo systemctl reload SERVICE` | Request a configuration reload if supported. |
| `sudo systemctl enable SERVICE` | Configure a service to start through its enablement dependencies, usually at boot. |
| `sudo systemctl disable SERVICE` | Remove a service’s enablement links. |
| `journalctl -b` | Display journal messages from the current boot. |
| `journalctl -u SERVICE` | Display a service’s journal messages. |
| `journalctl -p err -b` | Display errors and more severe messages from the current boot. |
| `journalctl -f` | Follow new journal messages. |
| `dmesg` | Display the kernel ring buffer. |
| `dmesg \| grep -i memory` | Filter kernel messages for memory-related text. |

## Networking & Troubleshooting

| Command | Purpose |
| --- | --- |
| `ip a` | Display interfaces and IP addresses. |
| `ip -br a` | Display a compact interface/address summary. |
| `ip link` | Display network link information. |
| `ip r` | Display routes. |
| `ip route get 8.8.8.8` | Display the route selected for a destination. |
| `ip neigh` | Display the neighbor table. |
| `ifconfig` | Display legacy interface information; prefer `ip` on modern Linux. |
| `ss -tulnp` | List listening TCP/UDP sockets and available process information. |
| `ss -tunp` | Display TCP/UDP sockets excluding listening sockets by default. |
| `netstat -tulnp` | Legacy alternative for listing listening sockets. |
| `ping -c 4 8.8.8.8` | Send four ICMP echo requests. |
| `traceroute example.com` | Attempt to trace network hops. |
| `tracepath example.com` | Trace a path and investigate path MTU. |
| `mtr example.com` | Combine repeated reachability checks with route information. |
| `dig example.com` | Query DNS, defaulting to A records. |
| `dig example.com MX` | Query mail exchanger records. |
| `dig @1.1.1.1 example.com` | Query a specified DNS resolver. |
| `nslookup example.com` | Perform a DNS lookup. |
| `getent hosts example.com` | Resolve a name through configured host lookup sources. |
| `resolvectl status` | Display resolver configuration where systemd-resolved is available. |
| `whois example.com` | Query available registration information. |
| `curl -I https://example.com` | Request HTTP headers using HEAD. |
| `curl -o FILE URL` | Download a resource to a named file. |
| `wget URL` | Download a resource. |
| `sudo tcpdump -ni INTERFACE -c 20` | Capture 20 packets on an authorized interface. |

## Remote Access & Transfers

| Command | Purpose |
| --- | --- |
| `ssh USER@HOST` | Open an SSH session. |
| `ssh -p 2222 USER@HOST` | Connect using a specified SSH port. |
| `sftp USER@HOST` | Start an interactive file-transfer session over SSH. |
| `scp FILE USER@HOST:/path/` | Copy a file to a remote host. |
| `rsync -av --dry-run SOURCE/ DESTINATION/` | Preview a directory synchronization. |
| `rsync -av SOURCE/ DESTINATION/` | Copy directory contents while preserving supported attributes. |

With rsync, a trailing slash on `SOURCE/` means “copy this directory’s contents.”

## Archives & Checksums

| Command | Purpose |
| --- | --- |
| `tar -czf archive.tar.gz DIRECTORY` | Create a gzip-compressed tar archive. |
| `tar -tzf archive.tar.gz` | List archive contents. |
| `tar -xzf archive.tar.gz` | Extract an archive into the current directory. |
| `zip -r archive.zip DIRECTORY` | Create a ZIP archive. |
| `unzip -l archive.zip` | List ZIP contents. |
| `unzip archive.zip -d DIRECTORY` | Extract a ZIP archive to a directory. |
| `gzip FILE` | Compress a file, normally replacing the original. |
| `gunzip FILE.gz` | Decompress a gzip file. |
| `sha256sum FILE` | Calculate a SHA-256 checksum. |
| `sha256sum -c checksums.txt` | Verify files against a checksum list. |

## Package Management: Debian / Ubuntu

| Command | Purpose |
| --- | --- |
| `sudo apt-get update` | Refresh repository package indexes. |
| `sudo apt-get upgrade` | Upgrade installed packages within apt-get upgrade constraints. |
| `sudo apt install PACKAGE` | Install a package. |
| `sudo apt remove PACKAGE` | Remove a package, normally keeping its configuration files. |
| `apt-cache search KEYWORD` | Search package names and descriptions. |
| `apt show PACKAGE` | Display package information. |
| `dpkg -l` | List package installation states. |
| `dpkg -S /path/to/file` | Identify the installed package owning a file. |
| `sudo dpkg --configure -a` | Configure unpacked packages awaiting configuration. |
| `sudo apt-get autoclean` | Remove cached packages that are no longer downloadable. |
| `sudo apt-get clean` | Remove downloaded packages from the local package cache. |

## Scheduling & Environment

| Command | Purpose |
| --- | --- |
| `crontab -l` | Display the current user’s cron jobs. |
| `crontab -e` | Edit the current user’s cron jobs. |
| `systemctl list-timers --all` | Display systemd timers. |
| `printenv` | Display exported environment variables; may contain secrets. |
| `printf '%s\n' "$PATH"` | Display the executable search path. |
| `export NAME=value` | Set an environment variable for subsequently launched programs. |
| `alias ll='ls -lah'` | Define an alias in the current shell. |

## Temporary Files

The original notes included:

```bash
sudo rm -rf /tmp/*
```

This recursively deletes matching non-hidden entries under `/tmp`. Running applications may depend on them. Prefer the system’s configured temporary-file cleanup mechanism for routine maintenance.

## Shutdown & Restart

Save work before running these commands.

| Command | Purpose |
| --- | --- |
| `sudo shutdown -h +10` | Schedule shutdown in ten minutes. |
| `sudo shutdown -c` | Cancel a scheduled shutdown. |
| `sudo systemctl reboot` | Restart the system. |
| `sudo systemctl poweroff` | Power off the system. |

---

<div align="center">

**Author / Gresa Hisa**

</div>
