# ICMP packet-capture forensics
| Local file | Purpose |
| --- | --- |
| `icmp_practice.pcap` | Practice packet capture. Open a copy in Wireshark and use `icmp.type == 8 || icmp.type == 0` to display IPv4 echo requests and replies. |
| `icmp_hunt.py` | Offline Scapy script that scores IPv4 requester and responder pairs. It compares echo requests and replies and reports indicators such as mismatched payloads, unusual sizes and timing patterns. |
| `icmp_detection.rules` | IDS rules for echo anomalies, such as unusual outbound payload sizes, unexpected echo codes or known payload signatures. The home-network variables and alert thresholds affect what gets flagged. |

With Scapy installed, run `python icmp_hunt.py icmp_practice.pcap` from the directory containing both files. Start with the highest-ranked pairs. Inspect the matching packets and compare their UTC times with Windows events. An incomplete capture can produce missing request/reply pairs, and legitimate diagnostics can use unusual packet sizes. Treat a score or rule match as a lead and corroborate it with other evidence.

For host-side events and UTC timelines, see [Windows event log forensics](../windows-logs/windows-network-forensics.md).

---

<div align="center">

**Author | Gresa Hisa**

</div>
