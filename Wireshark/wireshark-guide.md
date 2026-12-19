# Wireshark: Practical Guide, Tips, and Troubleshooting

Author: Gresa Hisa

A working reference for capturing traffic, understanding packets, investigating network problems, and analysing lab captures. Commands use example addresses: replace them with addresses from your own capture. Menu names can vary slightly between operating systems and versions.

## Contents

1. What Wireshark can show
2. Installation and capture setup
3. Your first useful capture
4. Reading packets and time
5. Capture filters versus display filters
6. Display filter reference
7. Following conversations and reassembly
8. Statistics and graphs
9. Ethernet, ARP, VLANs, and IPv6
10. DNS and DHCP
11. TCP analysis
12. UDP, ICMP, and ping spikes
13. HTTP, TLS, HTTP/2, and QUIC
14. TLS decryption for your own sessions
15. Files and application protocols
16. Wireless, VoIP, VPNs, and virtual machines
17. Security investigation workflow
18. TShark and companion tools
19. Productivity and advanced tips
20. Troubleshooting Wireshark itself
21. Practice labs
22. Reporting findings and official resources

## 1. What Wireshark can show

Wireshark decodes captured network traffic. Its value comes from connecting a user-visible symptom to the actual exchange: who asked for what, whether the response arrived, how long it took, and where the exchange stopped.

| Task | Useful evidence | Important limitation |
|---|---|---|
| Connection failure | DNS response, SYN attempts, resets, ICMP errors | Silence alone does not identify the device dropping traffic |
| Slow application | DNS timing, connection timing, request/response timing | A client capture cannot directly measure server CPU or database time |
| Packet loss | Sequence gaps, acknowledgements, retransmissions | Capture loss and offloading can mislead analysis |
| Unexpected traffic | Conversations, destinations, protocols, timing | An unfamiliar destination is not proof of malware |
| Protocol debugging | Header values, malformed messages, wrong ports | Dissector assumptions may need correction |
| Lab or CTF analysis | Streams, objects, names, metadata, plaintext payloads | Encryption limits visible content |

Wireshark only sees traffic available at the chosen capture point. A normal laptop on a switched network does not automatically see every other device's unicast traffic. Promiscuous mode does not bypass switches or decrypt Wi-Fi. Captures can contain private data; use your own systems or an authorised capture point and review files before sharing.

## 2. Installation and capture setup

Get installers from [wireshark.org](https://www.wireshark.org/download.html).

### Windows

1. Install Wireshark and the offered Npcap component for live capture.
2. Open Wireshark and identify the adapter actually carrying your test traffic.
3. Select Wi-Fi for wireless Internet access, Ethernet for a wired connection, or the VPN adapter for inner VPN traffic.
4. For applications talking to services on the same computer, select the Npcap loopback capture adapter.
5. If interfaces are missing, check Npcap installation and its administrator-access configuration before reinstalling everything.

You usually do not need to run the entire graphical application as administrator. Capture permissions and Npcap settings determine the required access.

### macOS

Install the official application and its supplied capture-permission helper when required. Interface names such as `en0` are not a guarantee of Wi-Fi: confirm the active interface. VPN traffic commonly uses an `utun` interface. Loopback traffic uses `lo0`.

### Linux / Parrot

Use your distribution's Wireshark package and documented non-root capture configuration. The capture helper needs permission; the full GUI should ordinarily run as your normal user. Group-membership changes may require logging out and back in.

### Choose the capture point deliberately

| Question | Capture location |
|---|---|
| What does this laptop send? | Laptop's active adapter |
| What enters an HTB VPN? | Tunnel interface, often `tun0` on Linux |
| What encrypted VPN tunnel crosses the Internet? | Physical adapter |
| What reaches a VM? | Guest interface or appropriate virtual switch/bridge |
| What do two remote hosts exchange? | Endpoint, TAP, or configured switch mirror/SPAN port |
| What does localhost send? | Loopback interface |

For difficult failures, simultaneous endpoint captures are often much more useful than one large capture from an unrelated location. Synchronise clocks and record the time offset if comparing files.

## 3. Your first useful capture

Use a small, controlled test before analysing a busy network.

1. Open Wireshark and select your active adapter.
2. Start without a restrictive capture filter.
3. In a terminal, run `nslookup example.com`, then ping your gateway a few times.
4. Open one page or reproduce the failing action once.
5. Stop after about 20–60 seconds.
6. Save as `baseline.pcapng`.
7. Enter `dns` in the display filter bar and apply it.
8. Clear the filter, then try `icmp || icmpv6`.
9. Select a packet and expand its protocol layers.
10. Record what you expected and what actually appeared.

If there is no DNS request, the application may have used a cache or encrypted DNS. `nslookup` creates a more explicit DNS test than simply reopening a browser tab. If there is no ICMP traffic, verify the adapter and whether the command used IPv4 or IPv6.

Prefer pcapng for working captures: it supports useful metadata such as interface information and comments. Keep an original capture before creating filtered derivatives.

## 4. Reading packets and time

### The three main panes

| Pane | Purpose | How to use it |
|---|---|---|
| Packet list | One row per captured frame | Find the exchange and its order |
| Packet details | Decoded protocol tree | Expand Ethernet, IP, TCP/UDP, application fields |
| Packet bytes | Actual bytes and character view | Map a decoded value to its bytes |

Select a field in the details pane to highlight its bytes. Right-click a useful field and apply it as a column, filter, or colour rule. This is safer than guessing field names.

### Read layers in order

For a TCP packet ask: which local link delivered it, which IP endpoints are involved, which ports identify the conversation, what TCP flags and sequence values mean, and which application message is present? A frame length includes more than application payload. TCP payload length and downloaded-file size are different measurements.

### Time is a measurement choice

| Value | Meaning | Common mistake |
|---|---|---|
| `frame.time_relative` | Time since capture start | Treating it as request duration |
| `frame.time_delta` | Gap from previous captured frame | Assuming unrelated background traffic belongs to the same request |
| `frame.time_delta_displayed` | Gap from previous displayed frame | Forgetting filtering changes the comparison |
| `tcp.time_delta` | Gap between packets in that TCP conversation when provided | Calling every gap network latency |
| `tcp.analysis.ack_rtt` | Observed acknowledgement timing for eligible TCP segments | Equating it with server processing time |

Use View → Time Display Format to choose relative or absolute time. Set a time reference on a key packet to measure events from that point. A packet gap may include application waiting, scheduling, congestion, or intentional idle time.

## 5. Capture filters versus display filters

| Property | Capture filter | Display filter |
|---|---|---|
| Applied | Before packets are stored | While analysing captured packets |
| Effect | Excludes nonmatching traffic from capture | Hides nonmatching packets from view |
| Syntax | libpcap/BPF style | Wireshark field expressions |
| Example | `host 192.168.1.10 and tcp port 443` | `ip.addr == 192.168.1.10 && tcp.port == 443` |
| Undo | Excluded packets are unavailable | Clear filter to restore view |

Start broad when the failure is uncertain. A filter containing only TCP/443 can hide the DNS or ICMP error that explains the problem.

### Capture filter examples

```text
host 192.168.1.10
src host 192.168.1.10
dst host 192.168.1.10
net 192.168.1.0/24
tcp port 443
udp port 53
port 53
host 192.168.1.10 and (tcp port 80 or tcp port 443)
not port 22
arp or icmp or port 53
```

`not port 22` is useful when remotely capturing over SSH, but it also excludes any investigation-relevant SSH traffic. Port numbers describe transport endpoints; port 443 does not prove TLS, and port 53 does not prove a legitimate DNS exchange.

## 6. Display filter reference

Enter these in the main display filter bar, not the capture-filter field. Replace example IPs, names, times, and stream numbers. Autocomplete and the field context menu help resolve version-specific names.

### Operators

```text
ip.addr == 192.168.1.10
tcp.port != 22
frame.len > 1400
tcp && ip.addr == 192.168.1.10
dns || arp
!(ip.addr == 192.168.1.10)
tcp.port in {80, 443, 8080}
http.host contains "example"
dns.qry.name matches "(?i)example[.]com$"
```

Use parentheses whenever mixing `&&` and `||`. `contains` searches a sequence; `matches` uses a regular expression. These are not interchangeable. A bare field such as `http.host` tests whether the field is present, not whether it has a particular value. To exclude a host clearly, use `!(ip.addr == address)`; packets may contain multiple address fields.

### Your original seven filters, explained

| Original filter | Actual meaning | Better use |
|---|---|---|
| `ip.addr == 192.168.204.129` | IPv4 source or destination matches | Isolate this host in both directions |
| `ip.dst == 192.168.1.43` | IPv4 destination matches | See packets sent towards this host |
| `tcp.port == 80 || udp.port == 80` | TCP or UDP source/destination port 80 | Keep only if both transports are relevant; ordinary HTTP/1 uses TCP |
| `tcp.dstport == 80` | TCP destination port 80 | Often client-to-server HTTP traffic; responses need the opposite direction |
| `http.host` | HTTP Host field exists | Use `http.host == "example.com"` for one host |
| `tcp.flags` | TCP flags field exists | Usually matches essentially all dissected TCP packets; choose specific flags |
| `http.request.method == "POST"` | Decoded HTTP POST requests | Does not reveal encrypted HTTPS without decryption |

### Hosts, networks, ports, and time

| Goal | Filter |
|---|---|
| IPv4 host | `ip.addr == 192.168.1.10` |
| IPv4 sender / recipient | `ip.src == 192.168.1.10` / `ip.dst == 192.168.1.10` |
| IPv4 subnet | `ip.addr == 192.168.1.0/24` |
| IPv6 host | `ipv6.addr == 2001:db8::10` |
| IPv6 sender | `ipv6.src == 2001:db8::10` |
| MAC address | `eth.addr == aa:bb:cc:dd:ee:ff` |
| TCP port, either direction | `tcp.port == 443` |
| UDP port, either direction | `udp.port == 443` |
| TCP conversation | `tcp.stream == 4` |
| UDP conversation | `udp.stream == 2` |
| Relative-time window | `frame.time_relative >= 10 && frame.time_relative <= 20` |
| Large frames | `frame.len > 1400` |
| Selected packet numbers | `frame.number in {10, 24, 67}` |

### DNS, web, and TLS

```text
dns
dns.flags.response == 0
dns.flags.response == 1
dns.flags.rcode != 0
dns.qry.name == "example.com"
dns.qry.type == 1
dns.qry.type == 28
dns.time > 0.2
http.request
http.response
http.request.method == "GET"
http.request.method == "POST"
http.response.code >= 400
http.host == "example.com"
http.request.uri contains "login"
tls
tls.handshake.type == 1
tls.handshake.extensions_server_name == "example.com"
http2
quic
```

DNS type 1 is A; 28 is AAAA. `dns.time > 0.2` means over 200 ms for matched response timing, not proof that the DNS service itself spent all that time processing. HTTP/2 and HTTP/3 have their own fields; HTTP/1 filters do not automatically cover them. Search their decoded headers with the details pane and build filters from the actual fields.

### TCP diagnostics

```text
tcp.flags.syn == 1 && tcp.flags.ack == 0
tcp.flags.syn == 1 && tcp.flags.ack == 1
tcp.flags.reset == 1
tcp.flags.fin == 1
tcp.len > 0
tcp.analysis.retransmission
tcp.analysis.fast_retransmission
tcp.analysis.spurious_retransmission
tcp.analysis.duplicate_ack
tcp.analysis.out_of_order
tcp.analysis.lost_segment
tcp.analysis.zero_window
tcp.analysis.window_full
tcp.analysis.ack_rtt > 0.1
```

These analysis flags are Wireshark's interpretation of the captured sequence. Confirm against raw sequence/ACK values and capture quality before calling a problem packet loss.

### Infrastructure and discovery

```text
arp
arp.opcode == 1
arp.opcode == 2
icmp || icmpv6
icmp.type == 8
icmp.type == 0
icmp.type == 3
icmpv6.type == 135 || icmpv6.type == 136
udp.port == 67 || udp.port == 68
udp.port == 546 || udp.port == 547
vlan
vlan.id == 10
stp
lldp
mdns
llmnr
nbns
```

The DHCP port filters avoid depending on historical `bootp` versus newer `dhcp` field naming. ICMPv6 types 135/136 are neighbour solicitation/advertisement.

### Payload searches

```text
tcp contains "example"
frame contains "example"
```

Useful for plaintext lab material, but packet-level searches can miss a string split across segments. Use stream reassembly for that case. Searches do not decrypt TLS. Text encoding, compression, and case also affect matches.

## 7. Following conversations and reassembly

1. Select a packet related to the action.
2. Right-click → Follow → TCP Stream, UDP Stream, or an appropriate supported application stream.
3. Examine each direction separately as well as the combined view.
4. Change representation between ASCII, UTF-8, hex, or raw where available.
5. Close the window and inspect the resulting stream filter.

Follow TCP Stream reconstructs captured stream bytes; one application message can span many packets, and one packet can contain several messages. It does not recover bytes that were never captured. HTTP/2 multiplexes requests within a connection, so isolate an application stream when needed. Following an encrypted TCP connection normally shows ciphertext.

### Decode As

If a known lab service runs on an unusual port, select a packet and use Analyze → Decode As to choose the expected protocol. Validate that decoding produces coherent fields. A wrong override can make ordinary bytes look malformed. Revert the override when done, preferably inside a dedicated profile.

### Reassembly tips

Check protocol preferences if fragmented IP or segmented application messages are not reconstructed. Start capturing before the connection opens. If the capture starts midway through a connection, some analysis and application decoding will be incomplete.

## 8. Statistics and graphs

Use statistics to decide where to look before reading individual packets.

| Tool | How to use it | What it answers |
|---|---|---|
| Capture File Properties | Inspect duration, interfaces, packet counts and available drop counters | Is this a complete enough recording? |
| Protocol Hierarchy | Inspect protocol proportions | What kinds of traffic dominate? |
| Endpoints | Sort by packets or bytes | Which addresses are active? |
| Conversations | Sort TCP/UDP conversations by bytes and duration | Which flows account for the traffic? |
| I/O Graphs | Add filtered graphs and choose interval/unit | When do spikes, pauses, and errors occur? |
| Flow Graph | Restrict to a short relevant exchange | In what order did endpoints communicate? |
| Expert Information | Review notes, warnings and errors | Which packets deserve investigation? |
| TCP Stream Graphs | Select a TCP flow and examine sequence, RTT, window or throughput views | How did one transfer behave over time? |

Some dialogs have a “Limit to display filter” option. Check it explicitly: filtering the main window does not guarantee every statistics view has the same scope.

### Build a useful I/O graph

1. Open Statistics → I/O Graphs.
2. Add one series for all relevant host traffic.
3. Add one for `tcp.analysis.retransmission`.
4. Add one for `dns` or your application protocol.
5. Set a one-second interval initially, then shorten it around the incident.
6. Compare timestamps with the symptom log.

Packets per second, bytes per second and bits per second answer different questions. A burst of small packets can have a high packet rate and low bandwidth. A zero-value interval can be normal application idle time.

### Expert Information is a starting point

A checksum warning may reflect NIC offloading. An apparent sequence gap may come from missing captured packets. A malformed message may reflect truncation or a wrong Decode As override. Treat the description as a lead and test it against the conversation.

## 9. Ethernet, ARP, VLANs, and IPv6

### ARP: “Who has this IPv4 address?”

Filter `arp`, then compare requests and replies. For a destination outside the local subnet, the sender normally resolves the gateway's MAC, not the remote server's MAC.

Repeated unanswered ARP requests can explain why no IP connection begins. Check whether the requested address is the expected gateway or local host. Multiple MACs claiming one IPv4 address can indicate a conflict, failover behaviour, or spoofing; compare timing and network configuration before deciding.

### VLAN tags

Use `vlan` or `vlan.id == 10`. Inspect 802.1Q details and any nested tags. A capture from an access port may contain untagged traffic even though the switch places it in a VLAN. Drivers or offloading may also remove tags before capture. Absence of a tag is not proof that VLANs are absent from the network.

### IPv6

Inspect `ipv6`, `icmpv6`, neighbour discovery, router advertisements, and DHCPv6 as appropriate. IPv6 neighbour discovery uses ICMPv6 rather than ARP. Link-local addresses can be entirely normal. Test both address families: a browser may try IPv6 and IPv4 differently, making one family appear fine while the other fails.

### MTU and fragmentation

When small requests work but large transfers stall, inspect IP fragmentation, ICMP “fragmentation needed” messages, and ICMPv6 Packet Too Big messages. Tunnels reduce usable packet size. Missing path-MTU signals can cause a black hole. Correlate packet size and retransmissions; changing MTU blindly can hide the cause.

## 10. DNS and DHCP

### Diagnose DNS from start to finish

1. Filter `dns` and locate the query for the exact name.
2. Check the destination resolver and query type.
3. Find the matching response; inspect transaction ID, endpoints and response code.
4. Expand returned A, AAAA, CNAME or other records.
5. Inspect response time and retries.
6. Check whether the client subsequently connects to a returned address.

NXDOMAIN means the queried name does not exist according to that response. SERVFAIL indicates a resolution failure. A successful DNS response does not prove the application service is reachable. CDN answers and multiple addresses are normal. A client can use cached or encrypted DNS, leaving no conventional port-53 exchange in your capture.

### DHCPv4 sequence

Discover → Offer → Request → Acknowledgement is the familiar initial allocation sequence. Renewals may look different.

Filter `udp.port == 67 || udp.port == 68`. Inspect transaction ID, client MAC, offered address, server identifier, mask, router and DNS options. Do not combine unrelated clients' packets into one sequence.

| Observed | Investigate next |
|---|---|
| Repeated Discover, no Offer | Server/relay reachability, VLAN, capture position |
| Offer but no Request | Client behaviour, conflicting offers, missing capture direction |
| Request but no ACK | Server response, relay, policy, NAK |
| ACK with wrong gateway/DNS | DHCP scope configuration |
| `169.254.x.x` address on client | Check whether valid DHCP configuration was obtained |

## 11. TCP analysis

### Connection lifecycle

The usual opening is SYN, SYN/ACK, ACK. Data then uses sequence numbers and acknowledgements. FIN normally participates in an orderly close; RST aborts or rejects a connection. A reset's meaning depends on when it occurs and which endpoint sends it.

1. Filter initial attempts: `tcp.flags.syn == 1 && tcp.flags.ack == 0`.
2. Select the target attempt and isolate `tcp.stream`.
3. Verify the SYN/ACK and final ACK.
4. Find the first application data and response.
5. Examine how the stream ends.

| Pattern | Possible interpretation | Evidence needed |
|---|---|---|
| SYN repeated, no answer | Drop, routing issue, unreachable/offline service | Capture at server or network path; ICMP; firewall logs |
| Immediate RST after SYN | Rejected connection or no listener | Sending endpoint and server listener state |
| Handshake completes, then long silence | Application waiting, missing request, protocol mismatch | Payload direction, app logs, server capture |
| Data retransmitted repeatedly | Lost data/ACK, capture issue, path trouble | ACK progression and capture completeness |
| Receiver advertises zero window | Receiver cannot currently accept more data | Window updates and receiver load |

### Sequence numbers in plain language

A TCP sequence number identifies a position in the byte stream. An ACK generally indicates the next byte expected. A retransmission sends bytes again because the sender has reason to believe they were not acknowledged. Duplicate ACKs and SACK blocks help indicate gaps, but can also appear with reordering.

Relative sequence numbers make streams easier to read. SYN and FIN each consume sequence space; payload length alone does not explain every increment.

### Separate the kinds of delay

Measure DNS first, then TCP establishment, then TLS negotiation, then application response. A slow first response after a fast handshake points to a different stage than unanswered SYNs. Client-side timing still combines network and endpoint effects; it cannot uniquely locate every delay.

### Throughput versus latency

A high-latency path can still carry a fast sustained transfer if enough data is in flight. Low throughput can reflect a small receive window, loss, congestion, an application-limited sender, or a receiver bottleneck. Examine the flow over a meaningful interval and compare application payload with link-level byte totals.

### Checksum and offload traps

Packets captured on the sending machine may be recorded before hardware inserts final checksums. Segmentation/coalescing can also make packet sizes and boundaries differ from the wire. Confirm with a remote capture before treating local checksum errors or unusually large segments as network corruption.

## 12. UDP, ICMP, and ping spikes

UDP has no TCP-style handshake, acknowledgements, or retransmissions. Some applications implement their own sequence and recovery mechanisms. To investigate UDP loss, use application fields, RTP sequence numbers, or captures at both ends; a UDP packet alone does not prove delivery.

### Investigate a ping spike

1. Capture on the active interface while reproducing the spike.
2. Ping the local gateway and an external host in parallel using separate terminals.
3. Filter `icmp || icmpv6`.
4. Match echo requests and replies by endpoints, identifier and sequence.
5. Look at request-to-reply timing and missing replies.
6. Compare the event with upload/download bursts in an I/O graph.
7. Repeat over Ethernet if possible to separate wireless effects from the wider path.

Gateway and external spikes together suggest a local-link, device, or local queue issue, but gateway ICMP prioritisation can distort that comparison. External-only spikes suggest a problem beyond the local link, subject to endpoint ICMP handling. Bursts during heavy upload are consistent with queueing/bufferbloat; they do not prove it alone.

An ordinary Wi-Fi IP capture generally does not provide all radio retransmission or signal information. Use monitor-mode radiotap data where supported to investigate radio behaviour.

### ICMP errors

Expand the original packet quoted inside an ICMP error. It can identify the TCP/UDP flow that triggered the message. “Destination unreachable” is a family of codes: inspect the code rather than stopping at the summary label. A host may ignore ping while accepting web connections.

## 13. HTTP, TLS, HTTP/2, and QUIC

### Plain HTTP

Filter `http.request`, inspect method, Host, URI and headers, then locate the response and status. Follow the stream for a small lab exchange. A POST is just a method; it does not automatically mean a login or successful submission. HTTP 200 does not guarantee application success, and redirects may be expected.

### HTTPS visibility

Without session secrets, you can usually investigate IPs, ports, direction, timing, sizes and parts of the handshake. You generally cannot read encrypted request URLs, cookies, POST bodies or response contents. DNS and TLS SNI may suggest a hostname, but encrypted DNS and Encrypted Client Hello can reduce that visibility.

TLS handshake version fields need context: a compatibility/legacy version field alone may not identify the negotiated TLS version. Inspect supported and selected versions where available. TLS 1.3 also encrypts much of the handshake after the initial hello exchange.

### HTTP/2

HTTP/2 multiplexes logical streams over a connection. A single TCP stream may contain many overlapping requests. After successful decoding/decryption, inspect HTTP/2 stream identifiers and headers. Do not assume a new TCP connection is created for every resource.

### QUIC and HTTP/3

QUIC commonly uses UDP/443 and incorporates TLS-based security. Start with `quic` and `udp.port == 443`, but recognise that neither filter guarantees all relevant traffic is present or decoded. QUIC Initial packets can expose some handshake metadata; application data requires suitable secrets. Connection IDs help track connections even if network endpoints change. TCP retransmission filters do not diagnose QUIC recovery.

## 14. TLS decryption for your own sessions

Use a supported application's session key log. This exports secrets for sessions created by that application; it is not a method for decrypting arbitrary captured HTTPS. Browser support, launch options and logging policy vary.

1. Choose a private key-log path.
2. Fully quit the supported browser so a new process inherits your settings.
3. Launch it with key logging enabled, using a temporary profile if appropriate.
4. Verify the key-log file actually grows.
5. Start capture before opening a fresh connection.
6. In Wireshark Preferences → Protocols → TLS, set the `(Pre)-Master-Secret log filename` to that file.
7. Reopen or redisect the capture and inspect the decoded application traffic.
8. Stop logging when finished and protect/delete secrets according to your lab needs.

### PowerShell example with Firefox

```powershell
$env:SSLKEYLOGFILE = Join-Path $env:TEMP 'wireshark-tls-keys.log'
& 'C:\Program Files\Mozilla Firefox\firefox.exe'
```

The executable path assumes that installation location. Close existing Firefox processes normally first. Afterwards, remove the variable from that terminal:

```powershell
Remove-Item Env:SSLKEYLOGFILE
```

Removing the variable does not erase the key file or change the environment of an already-running browser. Quit the logging browser to end that session.

### macOS / Linux examples

```bash
# macOS: start the actual Firefox executable after quitting Firefox.
SSLKEYLOGFILE="$HOME/wireshark-tls-keys.log" /Applications/Firefox.app/Contents/MacOS/firefox

# Linux: after quitting existing Firefox instances.
SSLKEYLOGFILE="$HOME/wireshark-tls-keys.log" firefox
```

If decryption fails, check file growth, application support, a fresh browser process, whether the right sessions were captured, missing packets, and the TLS preference path. A server RSA private key generally cannot decrypt modern forward-secret sessions or TLS 1.3. Do not post key logs or captures with embedded decryption secrets publicly.

## 15. Files and application protocols

### Export objects

Use File → Export Objects and choose an available supported protocol, such as HTTP. Select objects, inspect filenames and sizes, then save to a dedicated analysis directory. Availability depends on protocol support, complete data and decryption where needed. A partial capture can yield a partial object. Treat extracted files as untrusted data and do not execute them.

### Export packets versus export dissections

Export Specified Packets creates a packet subset suitable for reopening. Export Packet Dissections produces readable text or structured output, depending on the option. Exporting “displayed” packets can omit handshake or reassembly dependencies; include relevant context and keep the original.

### Other useful protocols

| Protocol | Start with | Inspect |
|---|---|---|
| SMB2/3 | `smb2` | Session setup, tree connect, paths, commands, status and timing; encryption hides payload |
| Kerberos | `kerberos` | Request/reply types, realm, principals and error codes; visibility depends on encryption |
| LDAP | `ldap` | Bind and search exchanges; TLS can hide application fields |
| FTP | `ftp || ftp-data` | Control conversation and separately negotiated data connections |
| SMTP | `smtp` | Commands, responses, STARTTLS transition |
| SSH | `ssh` | Initial negotiation and timing; session contents remain encrypted |
| NTP | `ntp` | Request/reply timing and server data; client capture alone is not a clock audit |
| SNMP | `snmp` | Requests, object identifiers, responses; visibility varies by security mode |

Use Decode As only when you know the service or have strong protocol evidence. Filter names identify dissectors, not a promise that every packet on a conventional port is that protocol.

## 16. Wireless, VoIP, VPNs, and virtual machines

### Wireless

Ordinary managed-mode capture usually shows your host's traffic as delivered by the driver. Monitor mode, where hardware/driver/OS support it, can expose 802.11 management/control frames and radiotap metadata.

For a wireless investigation: choose the correct channel and band, capture near the affected device, inspect beacons/association/disconnection messages, retry flags and signal information where provided. One adapter typically cannot fully observe every channel at once. A low signal measurement at the capture adapter is not necessarily the client's signal measurement. Encrypted 802.11 payload requires the appropriate decryption material and capture conditions.

### VoIP and RTP

1. Open Telephony → VoIP Calls or SIP Flows where available.
2. Identify call setup and teardown.
3. Open RTP Streams / RTP analysis for associated media.
4. Inspect sequence gaps, packet timing, jitter and direction.
5. Compare signalling addresses and media endpoints, especially across NAT.

One-way audio can result from a media path or NAT/firewall issue even when call setup succeeds. SIP over TLS and SRTP limit plaintext visibility. Missing RTP packets at your capture point are not automatically confirmed loss at the receiver. Playback depends on codec support, completeness and encryption.

### HTB and VPN captures

Capture on `tun0` or the actual tunnel interface to inspect inner lab traffic. On the physical interface, the same traffic may appear only as encrypted VPN packets. Verify routes before blaming Wireshark. Split tunnelling can send different destinations through different interfaces.

If the target page fails: inspect DNS/hosts resolution separately, then SYN/SYN-ACK, then HTTP Host or TLS hostname behaviour. A hosts-file mapping does not change the server's certificate or fix an application virtual-host configuration.

### VMs and containers

NAT, bridged and host-only networking expose different paths. Capturing in the guest shows the guest's view; capturing on the host's physical interface may show translated endpoints. Container traffic may cross loopback, bridges, veth pairs or a virtual switch. Record where the capture was taken before comparing addresses.

## 17. Security investigation workflow

Start with a question and a timeline instead of searching for suspicious words at random.

1. Record capture source, time zone, affected host and incident window.
2. Check capture completeness and protocol hierarchy.
3. Review endpoints and conversations for the affected host.
4. Separate internal services, normal browsing and unexplained flows.
5. Examine DNS names and subsequent connections.
6. Follow relevant streams and inspect available application metadata.
7. Compare with endpoint logs, process information, firewall or proxy logs.
8. Document packet numbers and alternate explanations.

| Pattern | Investigative lead | Why it is not a verdict |
|---|---|---|
| Many SYNs to different ports | Scanning or discovery | Monitoring and approved inventory can do this |
| Regular small outbound exchanges | Beaconing candidate | Health checks and sync clients are periodic |
| Long or unusual DNS labels | Possible encoded data | CDNs and legitimate services also use complex labels |
| Large outbound transfer | Possible data movement | Backups and uploads may be expected |
| ARP mapping changes | Conflict, failover, possible spoofing | Legitimate network changes can produce them |
| Repeated authentication errors | Misconfiguration or attempted access | Stale credentials and clock skew can explain failures |

Wireshark generally does not identify the local process responsible for a connection. Correlate endpoint socket/process information collected at the relevant time. TLS, QUIC and encrypted application protocols can hide content while leaving useful metadata.

## 18. TShark and companion tools

TShark provides capture and dissection from a terminal. Examples assume the tools are on PATH. On Windows you can call the executable using a full path and PowerShell's `&` operator, such as `& 'C:\Program Files\Wireshark\tshark.exe' -D`.

### Core commands

```bash
# List capture interfaces; select a real index from this output.
tshark -D

# Capture 60 seconds from interface 1 to a packet file.
tshark -i 1 -a duration:60 -w capture.pcapng

# Apply a capture filter before storing traffic.
tshark -i 1 -f 'host 192.168.1.10' -a duration:60 -w host.pcapng

# Read a saved capture and filter decoded packets.
tshark -r capture.pcapng -Y 'dns'

# Detailed decode of the selected TCP stream.
tshark -r capture.pcapng -Y 'tcp.stream == 4' -V

# Save a subset as packets, not text.
tshark -r capture.pcapng -Y 'ip.addr == 192.168.1.10' -w host-only.pcapng

# Protocol hierarchy and TCP conversation summaries.
tshark -r capture.pcapng -q -z io,phs
tshark -r capture.pcapng -q -z conv,tcp

# Reassemble a TCP stream as readable output.
tshark -r capture.pcapng -q -z follow,tcp,ascii,4
```

`-f` uses capture-filter syntax. `-Y` uses display-filter syntax. `-r` reads an existing file; `-w` writes raw packet data, not a readable report. Do not assume a live `-Y` filter can be combined with `-w` to restrict saved packets; use a capture filter for live storage or filter the saved capture afterwards.

### Export selected fields to CSV

```bash
tshark -r capture.pcapng -Y 'dns.flags.response == 0' -T fields -e frame.number -e frame.time_relative -e ip.src -e ipv6.src -e dns.qry.name -e dns.qry.type -E header=y -E separator=, -E quote=d > dns-queries.csv
```

This exports query rows. Empty IPv4/IPv6 cells are normal when the other address family is present. Repeated fields may need explicit occurrence/aggregation settings for downstream processing. Packet data can contain spreadsheet formulas; treat exported strings as untrusted if opening CSV in a spreadsheet.

### Find field names and export JSON

```bash
tshark -G fields
tshark -r capture.pcapng -Y 'dns' -T json > dns.json
```

Use the installed field registry and GUI autocomplete when a copied filter is rejected. JSON is useful for scripts; field exports are often smaller and easier to analyse.

### Dumpcap: bounded ring-buffer capture

```bash
dumpcap -D
dumpcap -i 1 -b filesize:50000 -b files:10 -w rolling.pcapng
```

This rotates approximately 50,000 kB per file and retains ten files. Older files are overwritten as the ring advances. Stop and preserve the relevant files immediately after the event. Ring buffers bound storage, but the oldest evidence disappears if you leave them running. Disk use is approximate, not a strict byte-for-byte guarantee.

### Capinfos, Editcap, Mergecap

```bash
# Inspect capture metadata.
capinfos capture.pcapng

# Create an analysis copy containing packet numbers 100 through 200.
editcap -r capture.pcapng excerpt.pcapng 100-200

# Merge captures by timestamp into a new file.
mergecap -w combined.pcapng client.pcapng server.pcapng
```

Merging does not synchronise clocks or automatically remove duplicate observations. Captures from different locations may contain different addresses because of NAT. Keep both originals and record offsets before drawing timing conclusions.

## 19. Productivity and advanced tips

### Build profiles for different jobs

Create separate configuration profiles for web debugging, network troubleshooting, VoIP and lab analysis. Give each useful columns, filters, colouring rules and protocol preferences. This keeps a lab Decode As override from confusing another investigation.

### Columns worth adding

Right-click an actual field → Apply as Column. Useful candidates include `tcp.stream`, `tcp.len`, `tcp.analysis.ack_rtt`, `dns.time`, source/destination ports and a displayed time delta. Avoid so many columns that the important ones become unreadable.

### Save frequently used filters

Save named filters or toolbar buttons for the affected host, DNS failures, resets and retransmissions. Use descriptive names and keep a note of what each filter excludes.

### Colour with a purpose

Create rules for resets, DNS failures, zero windows or the host under test. Rule order matters. A colour is your configured visual aid, not an inherent severity label.

### Search beyond the packet list

Use Find Packet to search packet bytes or decoded details as appropriate. Follow streams for content spanning segments. The packet list's Info text is a summary; it is not the complete protocol data.

### Turn off name resolution when it distracts

Numeric addresses are easier to compare and avoid ambiguous display names. External name resolution may generate additional DNS traffic and delay analysis. The name shown in a column is not always a hostname sent in the original packet.

### Use comments and packet marks

Mark key frames and add comments describing observations, such as “first SYN after user clicked login”. Avoid writing an unproven cause into the comment. Save comments in a format that supports them, such as pcapng.

### Capture length and performance

A shorter snapshot length reduces storage but can truncate application payload and break object recovery. For small controlled tests, capture full packets. For busy links, use dumpcap, an appropriate capture filter, fast local storage, and bounded files. Avoid expensive live dissection when capture fidelity matters more than watching the GUI.

### Remote capture

For remote endpoints, capturing locally there and transferring the saved file is often simplest. SSH-based capture interfaces may also be available. Exclude your capture transport where necessary to avoid capturing the capture stream itself. Do not assume remote capture enables visibility beyond the remote interface's normal access.

## 20. Troubleshooting Wireshark itself

| Problem | Check in order |
|---|---|
| No interfaces | Capture driver/helper installed; permissions; adapter active |
| No packets | Correct interface; no over-restrictive capture filter; traffic actually generated |
| Packets disappear after filtering | Clear display filter; check IPv4 versus IPv6; field availability |
| HTTPS appears as unreadable bytes | Expected encryption; use supported own-session key logging if content is required |
| HTTP filter finds nothing | HTTPS, HTTP/2, QUIC, wrong interface, cache, nonstandard port |
| VPN packets look encrypted | Capture inner tunnel traffic instead of only the physical link |
| Cannot see another device | Switch visibility; use endpoint capture or authorised mirror/TAP |
| Bad checksums only locally | Offloading; compare receiver-side capture |
| Exported file is incomplete | Capture started late; dropped/truncated packets; missing reassembly or secrets |
| Filter is rejected | Wrong filter type; spelling; renamed field; use autocomplete/context menu |
| Capture file grows rapidly | Stop broad capture; use ring buffer, duration limit, focused capture filter |
| Unusual giant packets | Segmentation/coalescing or special capture path; confirm on-wire view |
| “Malformed” protocol | Truncation; wrong Decode As; missing context; actual malformed data |
| Main graph disagrees with conversation view | Different scope, units, filters, interval or byte accounting |

Do not disable firewall or endpoint protection as a default Wireshark fix. First determine whether the packets were captured and which stage failed.

## 21. Practice labs

### Lab A: DNS to web connection

Capture on your active interface, run `nslookup example.com`, then open the site. Find the query and answer, then the subsequent connection. Check whether the browser actually used the same DNS exchange or a cache/encrypted resolver. Explain which hostname evidence was visible and which content was encrypted.

### Lab B: Plain HTTP on loopback

Create a new empty lab folder and put only a harmless `hello.txt` inside. From that folder run:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

Capture loopback, then request the file:

```bash
curl http://127.0.0.1:8000/hello.txt
```

On Windows, use `curl.exe` if `curl` is a PowerShell alias in your environment. Apply `tcp.port == 8000`; if HTTP is not decoded, use Decode As → HTTP. Find the GET and response, Follow TCP Stream, and export the object if supported. Stop the server with Ctrl+C. Binding loopback limits access to the local machine; serving a folder exposes its contents to clients that can reach the server.

### Lab C: A connection failure

In your lab, capture a request to a known test service that is intentionally stopped. Compare the result with a running service. Look for a reset, unanswered SYNs or another response; do not assume all operating systems and firewall configurations produce the same result. State the observed pattern rather than forcing it into a predetermined answer.

### Lab D: Ping and congestion

Capture gateway and external pings during idle time, then during a normal download or upload. Graph traffic volume and inspect matched echo timing. Compare Ethernet and Wi-Fi where available. Record whether the evidence supports local wireless delay, queueing or a wider-path issue, and what remains uncertain.

### Lab E: Own-session TLS decryption

Enable a supported browser's key log, capture a new session to a harmless site, configure the key file in Wireshark, and inspect the decoded protocol. Compare the same capture with the key log unset. Explain which metadata remains visible without secrets. End logging afterwards.

### Lab F: Offline investigation

Use an official sample capture from the resources below. Identify duration, endpoints, top conversations, main protocols and three key packet numbers. Follow one exchange and write a short account of what happened. Start with a small sample instead of a huge unrelated capture.

## 22. Reporting findings and official resources

### A useful finding includes evidence and limits

```text
Question: Why did the test connection fail?
Capture point: Client VPN interface.
Window: Exact timestamp and time zone.
Filter: tcp.stream == 4
Observation: Three SYN attempts; no SYN/ACK, RST or ICMP error visible.
Evidence: Packet numbers and timestamps.
Conclusion: No connection response reached this capture point.
Limit: This capture does not identify which device dropped or failed to send it.
Next check: Server-side capture and service/firewall logs.
```

Before sharing, inspect addresses, hostnames, account names, cookies, payloads, comments and embedded secrets. A filtered excerpt is not automatically anonymised. Retain the original privately if you need reproducibility.

### Official references

Use the installed Help pages when menu labels or fields differ; the online user guide can describe a development version.

- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/) — interface, capture, analysis and statistics chapters.
- [Display Filter Reference](https://www.wireshark.org/docs/dfref/) — exact protocol fields and supported versions.
- [Display Filter Syntax](https://www.wireshark.org/docs/man-pages/wireshark-filter.html) — operators, field tests and expressions.
- [TShark Manual](https://www.wireshark.org/docs/man-pages/tshark.html) — command-line options and statistics.
- [Dumpcap Manual](https://www.wireshark.org/docs/man-pages/dumpcap.html) — capture permissions, limits and ring buffers.
- [Editcap Manual](https://www.wireshark.org/docs/man-pages/editcap.html) — capture-file transformations.
- [Mergecap Manual](https://www.wireshark.org/docs/man-pages/mergecap.html) — merging captures.
- [Capinfos Manual](https://www.wireshark.org/docs/man-pages/capinfos.html) — capture metadata.
- [TLS Wiki](https://wiki.wireshark.org/TLS) — session secrets and decryption requirements.
- [Capture Setup](https://wiki.wireshark.org/CaptureSetup) — capture placement and platform considerations.
- [Sample Captures](https://wiki.wireshark.org/SampleCaptures) — practice files; inspect extracted content as untrusted.

This guide consolidates the seven unique filters in the supplied notes and adds original practical workflows. Commands are reference examples, not results from a capture performed on your machine.

---

<div align="center">

**Author / Gresa Hisa**

</div>
