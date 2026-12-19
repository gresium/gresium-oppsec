# DoS / Stress Testing

Load-testing your **own** web server to find its breaking point, verify rate
limiting, and check that your DDoS protection kicks in.

>  **Only test systems you own or have explicit written permission to test.**
> Running these against systems you don't own is illegal in most countries.
> Notify your hosting provider first (some auto-suspend on flood detection),
> test at low-traffic hours, start small, and keep a way to stop quickly.

---

## 1. What a DoS test is for

A Denial-of-Service test simulates high traffic or malformed requests against your
own server to see how it behaves under stress:

- **Find the breaking point** — how many requests/sec before it degrades.
- **Test rate limiting** — does your WAF / nginx config block floods?
- **Test CDN/DDoS protection** — does Cloudflare step in automatically?
- **Benchmark improvements** — did your tuning actually help?

### Before you start — checklist

- [ ] Notify your hosting provider
- [ ] Run at low-traffic hours
- [ ] Start with low request counts, ramp up slowly
- [ ] Have a stop command ready (`Ctrl+C`)
- [ ] Know your server specs (RAM, CPU, connection limits)
- [ ] Back up your site/config

---

## 2. Apache Benchmark (`ab`) — simplest HTTP load test

```bash
sudo apt install apache2-utils
ab -n 1000 -c 50 https://yoursite.com/
#   -n 1000 : total requests   -c 50 : concurrent requests
#   -t 30   : run for 30s instead of a fixed count
#   -H 'X: y' : add a header    -p body.txt -T application/json : POST
```

Ramp up gradually:

```bash
ab -n 100  -c 10  https://yoursite.com/    # warm-up
ab -n 500  -c 50  https://yoursite.com/    # medium
ab -n 2000 -c 100 https://yoursite.com/    # heavier
ab -n 5000 -c 200 https://yoursite.com/    # serious load
```

Reading the output: `Requests per second` = throughput, `Time per request` = avg
latency, **`Failed requests`** — once this climbs above 0, the server is buckling.

## 3. wrk — modern, faster HTTP benchmarking

```bash
sudo apt install wrk
wrk -t4 -c100 -d30s https://yoursite.com/
#   -t4 : 4 threads   -c100 : 100 connections   -d30s : for 30 seconds
```

POST with a Lua script:

```lua
-- post.lua
wrk.method = "POST"
wrk.body   = '{"test": true}'
wrk.headers["Content-Type"] = "application/json"
```
```bash
wrk -t4 -c100 -d30s -s post.lua https://yoursite.com/api
```

## 4. siege — another HTTP load tester

```bash
sudo apt install siege
siege -c 50 -t 30s https://yoursite.com/   # 50 concurrent users for 30s
```

## 5. hping3 — network/TCP level

Good for testing SYN-flood resilience, firewall rules and connection limits.

```bash
sudo apt install hping3
sudo hping3 -S -p 80 --faster yoursite.com     # start gentle (~10 pps)
sudo hping3 -S -p 80 -i u1000 yoursite.com     # 1 packet / 1000 microseconds
sudo hping3 -S --flood -V -p 80 yoursite.com   # full flood — careful, massive traffic
#   -S : SYN   -p : port   --flood : as fast as possible   -V : verbose
```
Always start with `--faster` before `--flood`. `Ctrl+C` to stop.

## 6. Slowloris — application layer, low bandwidth

Opens many partial HTTP connections and holds them open, exhausting the server's
connection pool. Hits **Apache** hard; **nginx** is largely immune by default.

```bash
pip install slowloris
slowloris yoursite.com
slowloris yoursite.com -p 443 --https
slowloris yoursite.com -s 500          # 500 connections
```

## 7. Metasploit auxiliary DoS modules

```bash
msfconsole
search type:auxiliary dos
use auxiliary/dos/http/slowloris
set RHOST yoursite.com
set RPORT 80
run
```

> **A note on LOIC / HOIC:** these GUI "stresser" tools are mostly used for illegal
> DDoS and offer nothing `ab`/`wrk`/`hping3` don't for legitimate testing. Skip them.

## 8. More tools worth knowing

**Slow-attack / HTTP:**
```bash
slowhttptest -c 1000 -H -i 10 -r 200 -u https://yoursite.com/   # Slowloris-style (slow headers)
slowhttptest -c 1000 -B -i 10 -r 200 -u https://yoursite.com/   # slow POST body
goldeneye https://yoursite.com/ -w 50 -s 100                    # HTTP GET/POST flood
hulk https://yoursite.com/                                      # unique-request flood
```

**Network level:**
```bash
sudo t50 192.168.1.10 --flood --turbo -S         # multi-protocol packet flood (lab only)
sudo nping --tcp -p 80 --flags syn --rate 1000 192.168.1.10   # crafted SYN load (nmap suite)
# custom packets with scapy (Python):
#   send(IP(dst="192.168.1.10")/TCP(dport=80,flags="S"), loop=1)
```

**Modern load testers (best for real benchmarking):**
```bash
k6 run script.js                                 # scriptable load testing (JS)
echo "GET https://yoursite.com/" | vegeta attack -rate=100 -duration=30s | vegeta report
locust -f locustfile.py --host https://yoursite.com   # Python, web UI, ramp profiles
artillery quick --count 50 --num 100 https://yoursite.com/
```

---

## 9. Monitor the server during tests

Run these on the server in a second SSH session:

```bash
htop                                              # live CPU + memory
watch -n1 'ss -s'                                 # connection summary
watch -n1 'ss -ant | grep :80 | wc -l'            # count connections to :80
tail -f /var/log/nginx/access.log                 # live request log
watch -n2 'curl -o /dev/null -s -w "%{http_code}\n" https://yoursite.com/'  # is it still up?
```

## 10. Interpreting results

| Observation | Meaning | Action |
|---|---|---|
| Failed requests = 0 | handling load fine | increase load |
| Failed requests > 0 | starting to struggle | note the threshold |
| Response time spikes | overloaded but alive | check connection limits |
| Stops responding | limit found | stop, review config |
| Cloudflare 503 | CDN blocked you | protection works |
| HTTP 429 | rate limit triggered | protection works |

## 11. Hardening after testing (blue team)

**nginx rate limiting:**
```nginx
limit_req_zone $binary_remote_addr zone=one:10m rate=30r/m;
server {
    location / { limit_req zone=one burst=10 nodelay; }
}
```

**nginx connection limits:**
```nginx
limit_conn_zone $binary_remote_addr zone=addr:10m;
limit_conn addr 10;        # max 10 connections per IP
```

- **Cloudflare** (free tier) absorbs most volumetric attacks — point DNS to it, enable proxy (orange cloud).
- **fail2ban** — auto-ban repeat offenders:
  ```bash
  sudo apt install fail2ban
  # configure /etc/fail2ban/jail.local for your web server
  ```

---

### Cheat sheet

```bash
ab -n 1000 -c 50 https://yoursite.com/
wrk -t4 -c100 -d30s https://yoursite.com/
sudo hping3 -S --flood -p 80 yoursite.com
slowloris yoursite.com -s 200
watch -n1 'ss -ant | grep :80 | wc -l'
```

---

# Advanced

## Know the mechanism you're testing

```text
Volumetric (L3/4)   saturate bandwidth / packet rate            -> test upstream + CDN scrubbing
State exhaustion    fill conntrack / TCP state / TLS handshakes  -> SYN flood, THC-SSL-DoS
Connection slow     hold many half-open requests open           -> Slowloris, slow POST (R-U-Dead-Yet)
App/compute         hit the most expensive endpoint cheaply      -> search, report export, regex (ReDoS)
Protocol/logic      amplification, HTTP/2 multiplexing abuse      -> understand to defend, don't launch at others
```
The cheapest effective test targets **compute asymmetry**: find the endpoint where
one small request costs the server the most (unindexed search, PDF/report
generation, zip download, heavy regex) and benchmark *that*, not the homepage.

## Layer-7 slow attacks — why they work

```bash
# Slowloris: open many connections, send a partial header, never finish ->
# exhausts the worker/connection pool at almost no bandwidth. Apache prefork is vulnerable;
# nginx/event MPM largely aren't (they buffer). Test both to prove your config.
slowhttptest -c 500 -H -g -o slow_header -i 10 -r 50 -t GET -u https://yoursite.com/   # slow headers, with report
slowhttptest -c 500 -B -g -o slow_body   -i 10 -r 50 -u https://yoursite.com/          # slow POST body
slowhttptest -c 500 -X -g -o slow_read   -u https://yoursite.com/                      # slow read (tiny window)
```

## HTTP/2 considerations

Modern servers multiplex many streams per connection. Stream-reset abuse
("rapid reset", CVE-2023-44487) let a few connections create huge request volume.
Test your own stack's HTTP/2 stream limits (`h2load`) and confirm your reverse
proxy caps `max_concurrent_streams` and resets.

```bash
h2load -n 100000 -c 100 -m 100 https://yoursite.com/   # HTTP/2 load with 100 streams/conn
```

## Distributed / realistic load

```bash
# k6 with a ramping profile (realistic user curve)
k6 run --vus 500 --stage 30s:100,2m:500,30s:0 script.js
# locust distributed across workers
locust -f lf.py --master ; locust -f lf.py --worker --master-host MASTER   # xN workers
# vegeta with a target list + latency histogram
vegeta attack -targets=targets.txt -rate=500 -duration=60s | vegeta report -type=hdrplot
```

## Measuring the break precisely

```bash
# bisect the failure point: ramp concurrency until p99 latency or error-rate crosses your SLO
for c in 50 100 200 400 800; do
  echo "c=$c"; wrk -t8 -c$c -d20s --latency https://yoursite.com/ | grep -E '99%|Requests/sec|Non-2xx';
done
# server side, correlate with:
watch -n1 'cat /proc/sys/net/netfilter/nf_conntrack_count; ss -s | head -1'
```

## Defender's reading of the results

- Found the knee at low concurrency → worker/conn pool too small or a slow endpoint.
- conntrack table filling → raise `nf_conntrack_max`, add SYN cookies (`net.ipv4.tcp_syncookies=1`).
- CPU-bound on one endpoint → cache it, add a queue/timeout, or rate-limit that route specifically.
- Upstream saturates before the app → you need CDN/scrubbing, not app tuning.

---

<div align="center">

**Author / Gresa Hisa**

</div>
