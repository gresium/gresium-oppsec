# Burp Suite Community Edition: In-Depth Practical Guide

Author: Gresa Hisa

A manual web-testing handbook: tools, setup, workflows, use cases, reference lists, tips, troubleshooting, and hands-on exercises. Edition differences checked against PortSwigger's documentation on 5 November 2026. Interfaces change; use Settings search and the installed help when labels differ.

Examples are for your own applications, authorised assessments, HTB/THM targets, and deliberately vulnerable labs. Substitute the actual lab hostname and your own test accounts. This is a reusable guide, not a claim that any target has been tested.

## Contents

1. What Burp does and when to use it
2. Community versus Professional
3. Interface and tool chooser
4. Installation and first setup
5. External browsers, certificates, and proxy troubleshooting
6. Scope and manual application mapping
7. Reading HTTP requests and responses
8. Proxy: intercept, history, and response editing
9. Repeater: the main manual-testing workspace
10. Intruder: small controlled test sets
11. Decoder and encoding reference
12. Comparer and meaningful response differences
13. Sequencer and token randomness
14. Logger, Organizer, Inspector, and the event log
15. Match and replace rules
16. Cookies, sessions, CSRF tokens, and macros
17. Authentication and access-control workflows
18. API, JSON, GraphQL, and WebSocket workflows
19. Injection and input-handling workflows
20. Browser security: CSRF, CORS, clickjacking, and redirects
21. Business logic, races, and advanced topics
22. DOM Invader and Clickbandit
23. Extensions and BApp Store
24. Mobile apps, VPNs, virtual machines, and command-line clients
25. Quick-reference lists
26. Ready-to-use small lab payload lists
27. Wordlist selection and external resources
28. A complete assessment workflow
29. Troubleshooting decision tables
30. Productivity tips and common mistakes
31. Practical exercises
32. Evidence, saving work, and reporting
33. Official documentation and learning paths

## 1. What Burp does and when to use it

Burp sits between a configured client and a web application. It lets you see application messages, pause them, edit them, replay them, and compare the result. Its strength is showing what the server actually receives and returns, even when the browser interface hides the details.

Typical work includes:

- Understanding how a website or API works.
- Finding which request changes a profile, creates an object, uploads a file, or fetches a document.
- Testing whether the server trusts a value that the browser normally controls.
- Comparing access between two test users or roles.
- Investigating cookies, authentication, expiry, logout, and anti-CSRF mechanisms.
- Checking input handling and browser-side security in a lab.
- Reproducing a bug for a developer using the smallest possible request.
- Debugging HTTP headers, redirects, content types, and application errors.

### Burp versus Wireshark

| Question | Better starting point |
|---|---|
| What JSON did the application send? | Burp |
| What happens if this parameter changes? | Burp Repeater |
| Can user B read user A's lab document? | Burp with two controlled sessions |
| Did TCP establish? Were packets retransmitted? | Wireshark |
| Why is DNS failing or ping spiking? | Wireshark and network tools |
| What traffic ignores my HTTP proxy? | Wireshark plus client configuration |
| How does client-side JavaScript process input? | Browser DevTools and DOM Invader |

Burp is an application proxy, not a general packet sniffer. It does not automatically capture every program's traffic. It also does not magically decrypt existing HTTPS captures: HTTPS interception works because the configured client trusts Burp's CA and establishes a TLS connection through it. The Burp-to-server connection is a separate connection.

## 2. Community versus Professional

Community is a capable manual toolkit. Plan work around its actual features instead of following a tutorial that assumes a paid Scanner or persistent project.

| Capability | Community | Professional distinction |
|---|---|---|
| HTTP/HTTPS Proxy and history | Included | Included |
| WebSocket interception/history | Included | Included |
| Manual Target site map and scope | Included | Automated crawling adds coverage in Pro |
| Repeater | Included | Some extra automation/AI features are separate |
| Decoder, Comparer, Sequencer | Included | Included |
| Intruder | Limited/demo, throttled | Full version for larger automated jobs |
| Logger, Inspector, Organizer | Included in current desktop tools | Disk persistence still depends on project support |
| DOM Invader and Clickbandit | Included | Included |
| Extensions | Community-compatible extensions | Some extensions/functions require Pro |
| Standard settings-based match/replace | Included | Script-mode match/replace is Pro |
| Session-handling rules and macros | Available | Scanner-specific behaviour requires Scanner |
| Built-in vulnerability Scanner | Not included | Pro |
| Automated crawl and content discovery | No built-in Pro crawler workflow | Pro |
| Save/reopen complete Burp project files | Not included | Pro |
| Built-in Collaborator/OAST client | Not included | Pro |
| Suite-wide Search tool | Pro feature | Local message searches and table filters are different |
| Scanner-generated vulnerability reports | Not included | Pro |

Do not assume a visible menu item is licensed in Community. Product documentation often covers both editions and marks paid features inline. An extension also cannot simply turn Community into the licensed Burp Scanner.

**Important for long sessions:** rename and annotate tabs while working, but export important requests, responses, notes, and settings before closing. A temporary project is not a resumable project file.

## 3. Interface and tool chooser

| Component | Purpose | First useful action |
|---|---|---|
| Dashboard | Task/status overview | Look for errors or active tasks; many scan controls are Pro |
| Target | Scope and observed site map | Add the exact lab host to scope |
| Proxy | Capture client traffic and pause selected messages | Open Burp's browser with interception off |
| Repeater | Edit and resend one request at a time | Send a captured request and establish a baseline |
| Intruder | Apply a payload list to selected positions | Mark one parameter and use five values |
| Decoder | Convert encodings and compute supported hashes | Decode one captured value |
| Comparer | Visual difference between two data items | Compare two response bodies |
| Sequencer | Statistical analysis of token samples | Identify the token field before collecting samples |
| Logger | HTTP traffic generated across Burp tools | Inspect what Repeater or an extension actually sent |
| Organizer | Collect and annotate messages | Store a baseline and an interesting variation |
| Inspector | Structured message editing in the side panel | Edit a parameter without breaking its encoding |
| Extensions | Install and manage additional functionality | Install only what the current task needs |
| Settings | Tool, session, network, and UI configuration | Search for listener, scope, redirects, or hotkeys |
| Event log | Burp operational messages | Investigate connection/TLS/extension errors |

These work together. A useful route is Proxy history → Repeater → Comparer → Organizer/notes. You do not need to start every task in Intruder.

## 4. Installation and first setup

1. Download [Burp Suite Community Edition](https://portswigger.net/burp/communitydownload) from PortSwigger.
2. Prefer the native installer for your operating system. A standalone JAR can require a compatible Java runtime; check current requirements.
3. Start a temporary project and use default settings for the first test.
4. Go to Proxy → Intercept and turn interception **off** initially.
5. Select Open browser. The built-in browser is already configured for Burp.
6. Open your lab or your own local web app.
7. Visit Proxy → HTTP history and verify requests appear.
8. Add the precise lab host to scope and filter the history to it.
9. Right-click a request → Send to Repeater.
10. In Repeater, send it unchanged before modifying anything.

### First-session checklist

- [ ] Correct Community installation.
- [ ] Proxy listener running, commonly `127.0.0.1:8080`.
- [ ] Built-in browser loads the target.
- [ ] HTTP history contains its requests.
- [ ] HTTPS content is visible without browser certificate warnings.
- [ ] Correct target host, scheme, and port are in scope.
- [ ] Baseline Repeater request works.
- [ ] A place for exported evidence and notes exists.

Burp's listener port is the proxy's local port, not the target service's port. A target running on port 8000 can still be proxied through Burp on 8080.

## 5. External browsers, certificates, and proxy troubleshooting

Use a separate testing browser/profile so cookies, certificate trust, and proxy settings do not mix with normal browsing.

### Configure an external browser

1. Confirm the listener address and port in Burp's Proxy settings.
2. Set the browser's HTTP proxy to that address, normally `127.0.0.1`, port `8080`.
3. Configure HTTPS to use the same HTTP proxy. This does not mean Burp's listener itself must be an HTTPS proxy endpoint.
4. Turn interception off.
5. Visit `http://burp` through the configured proxy and download the CA certificate.
6. Import the certificate into the relevant trust store using PortSwigger's browser-specific instructions.
7. Restart the test browser if required, visit a lab HTTPS page, and confirm both page loading and readable history.

Firefox can use its own trust configuration; other browsers may involve operating-system trust. Follow the exact platform instructions rather than importing the certificate into an unrelated store. Do not install the CA widely when a dedicated test profile suffices. Keep Burp's CA private key private.

### Diagnose the layer that failed

| Observation | Likely area | Next check |
|---|---|---|
| Built-in browser works; external browser does not | External proxy or certificate configuration | Compare proxy host/port and trust store |
| HTTP works; HTTPS fails | CA trust, pinning, TLS, or passthrough | Read the precise browser and event-log error |
| Browser waits; message is in Intercept | Expected pause | Forward it or turn interception off |
| Browser loads; history stays empty | Proxy bypass, wrong instance, filters, cache | Clear filters; make a fresh request |
| Only localhost bypasses Burp | Browser loopback bypass policy | Use built-in browser or documented loopback-proxy configuration |
| Neither browser works through Burp | Listener, route, upstream proxy, target, DNS | Verify listener and compare a direct request |

FoxyProxy-style switching can be convenient, but an extension is optional. Always confirm that the active profile uses the Burp instance you are actually watching.

## 6. Scope and manual application mapping

### Scope is a filter/configuration boundary, not a universal firewall

Add the intended protocol, hostname, port, and path range in Target/Scope settings. Restrict intercept and match/replace rules explicitly where appropriate. A history filter only hides rows; it does not stop the browser making out-of-scope requests. Redirects, analytics, identity providers, and extensions can still involve other hosts.

### Build a map through normal use

Browse the app as a legitimate test user. Open menus, submit forms, view objects, and use search. Then inspect the site map and history for the requests supporting those actions. Community mapping is driven by what you visit and observe; it is not the Pro automated crawler.

Create this inventory:

| Feature | Request | Inputs | Identity/state | What to verify |
|---|---|---|---|---|
| View profile | `GET /api/profile` | Session | Logged in | Correct account returned |
| View document | `GET /api/documents/101` | Object ID | User A | Ownership checked |
| Update profile | `PATCH /api/profile` | JSON fields | Session and CSRF context | Server permits only intended fields |
| Search | `GET /search?q=...` | Query | Guest/user | Input handling and output context |
| Upload | `POST /api/upload` | File, metadata | User | Validation and storage controls |
| Reset password | App-specific | Account identifier, token | Controlled test account | Token lifecycle and account binding |

Visible links are only part of the application. Requests from JavaScript, background API calls, mobile clients, and documented API schemas can reveal additional functionality. Finding a path in JavaScript is not proof that it is reachable or vulnerable.

## 7. Reading HTTP requests and responses

### Example request

```http
POST /api/profile HTTP/1.1
Host: lab.example
Cookie: session=REDACTED
Content-Type: application/json
X-CSRF-Token: TEST_TOKEN

{"displayName":"Gres","timezone":"Europe/Zurich"}
```

The first line gives method, path, and HTTP version. Headers carry metadata and credentials. A blank line separates headers from the body. Burp normally updates Content-Length for edited requests; do not copy a stale length into a manual message.

### What to inspect

- **Destination:** Repeater's actual target host, port, and TLS setting.
- **Routing:** path, query string, Host, and HTTP/2 authority where applicable.
- **Identity:** cookies, Authorization header, API keys, client certificates.
- **Input locations:** URL path, query, body, headers, cookies, file names.
- **Representation:** form encoding, JSON, multipart, XML, or application-specific binary data.
- **State:** nonce, CSRF token, object ownership, previous workflow steps.

### Response example

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store

{"displayName":"Gres","updated":true}
```

A status code is not the whole outcome. A 200 response can contain an error object; a 302 can redirect to login; an accepted mutation can fail later. Inspect the body and, for state changes, verify the resulting state separately.

### Common body formats

| Format | Example | Editing detail |
|---|---|---|
| URL query | `?q=hello&page=1` | `&` separates parameters; encode literal separators |
| Form body | `name=Gres&city=Baden` | `+` commonly means space in form encoding |
| JSON | `{"enabled":true,"count":1}` | Preserve types, quotes, commas and braces |
| Multipart | File parts separated by a boundary | Preserve boundary and per-part headers |
| XML | `<name>Gres</name>` | Preserve well-formed structure |
| GraphQL JSON envelope | `{"query":"query { __typename }"}` | JSON escaping and GraphQL syntax both matter |

## 8. Proxy: intercept, history, and response editing

### Intercept one request

1. Turn Intercept on.
2. Trigger one action in the test browser.
3. Check method, path, and target so you edit the intended message.
4. Change one harmless value, such as a lab display name.
5. Forward the message and allow remaining requests through.
6. Observe the result and HTTP history.
7. Turn interception off when finished.

Forward lets the pending message continue. Drop prevents it from continuing through Burp. One page can create many requests, so leaving interception on for everything often looks like a broken browser.

### Browse with interception off

Burp still records proxied messages when interception is off. This is usually the fastest way to learn an app. Filter HTTP history by target, method, MIME type, response status, or text where the filter supports it. Clear filters before concluding that traffic is missing.

### Intercept and edit a response

Use the intercepted request's context menu or response-interception rules to hold the matching response. In a local lab, change a visible label or a JSON feature flag and forward it. Observe whether the browser changes while server-side permissions remain the same.

This is a useful lesson: editing a response to display “admin” does not grant server-side administrator rights. Similarly, removing a disabled button in the UI is not proof of an access-control vulnerability. Verify the underlying privileged request separately with the proper test identity.

### HTTPS passthrough

Passthrough can keep selected TLS destinations working without decrypting them, for example when a client does not accept interception. The tradeoff is losing readable HTTP content for those connections. It is not a fix if the purpose is to inspect that content.

## 9. Repeater: the main manual-testing workspace

### Reliable method

1. Send an authentic captured request to Repeater.
2. Name the tab, for example `A - own document - baseline`.
3. Send unchanged and confirm the expected response.
4. Duplicate the tab for a variation.
5. Change one variable.
6. Compare status, headers, body, timing, and resulting state.
7. Repeat a baseline if the result is surprising.
8. Record the exact variation and conclusion.

### Useful Repeater tests

- Change one object ID between objects owned by your two lab accounts.
- Remove a session cookie and observe unauthenticated behaviour.
- Remove one optional parameter and see the default.
- Change a JSON string to a number, null, array, or boolean.
- Compare a valid value with a small out-of-range value.
- Replay a request after logout or token expiry.
- Inspect each redirect rather than only the final page.
- Send the same intended operation through a documented alternative method or content type in a lab.

### Target versus Host

The host in the request text and the actual destination configured in Repeater are related but distinct. Changing `Host:` alone does not guarantee that Burp connects to another IP or hostname. Check the destination and TLS attributes. This matters especially in virtual-host labs.

### Redirects and cookies

Start with redirects not followed automatically so you see whether the first response is a login redirect or a real result. Review follow-redirect settings and cookie processing. Repeater is not a full browser: it does not execute page JavaScript or enforce browser-origin rules. Browser cookies and Repeater session state are not automatically interchangeable in every workflow.

### History, grouping, and sequences

Use a tab's request/response history to compare iterations. Group related requests, such as fetch form → submit form → verify state. Group sending supports sequential and parallel workflows in current Repeater; prerequisites depend on transport and connection settings. Grouping does not automatically extract a fresh token from one response and insert it into another. Use manual updates or an explicitly configured session macro for dependencies.

### HTTP/2

Use Inspector's protocol attribute to inspect or change a request's HTTP version where supported. Burp can render HTTP/2 using an HTTP/1-like editor view; those text lines are not the literal wire format. Pseudo-headers such as `:authority` belong to HTTP/2. A version change can alter connection reuse and routing behaviour, so record it as a test variable.

### Timing

Repeat both baseline and variation several times, control connection reuse, and look for a consistent pattern. One slow response is weak evidence. Burp, TLS establishment, networks, cache state, and server load can all contribute.

## 10. Intruder: small controlled test sets

Intruder substitutes payloads into selected parts of a request. Community's throttled/demo version is useful for learning and small comparisons. It is not a good basis for a huge brute-force job.

### Configure a small test

1. Send a known-working request to Intruder.
2. Clear automatically selected positions.
3. Select only the value you want to vary and add a position.
4. Choose an attack type.
5. Enter a short list, such as `0`, `1`, `2`, `-1`, `abc` for a lab numeric input.
6. Review payload encoding so values are not double-encoded.
7. Keep the request valid and the authentication current.
8. Start, then inspect actual request/response pairs, not only sorted rows.
9. Send any interesting result back to Repeater to confirm it.

The `§` markers denote substitution positions in Burp's editor. They are not literal payload characters to add to a normal request.

### Attack types with harmless examples

Assume two positions, `colour` and `size`.

| Type | How values are assigned | Request count, excluding extras | Example |
|---|---|---|---|
| Sniper | Change one position at a time using one list | positions × list length | Try each boundary independently |
| Battering ram | Put the same list item in every marked position | list length | Repeat one value in two mirrored fields |
| Pitchfork | Advance separate lists together | shortest list length | Pair `red/S`, then `blue/M` |
| Cluster bomb | Try every combination of separate lists | product of list lengths | 3 colours × 2 sizes = 6 |

Two positions with four values each produce 8 Sniper requests, 4 Battering ram requests, 4 Pitchfork requests if both lists have four values, or 16 Cluster bomb combinations. Retries, redirects, baselines, macros, and extensions may add traffic beyond these counts.

### Read the results

| Result field | Useful interpretation | Pitfall |
|---|---|---|
| Status | Distinguishes response classes | Custom error pages can all return 200 |
| Length | Finds unusual bodies | Timestamps, random IDs and compression create noise |
| Time | Suggests a repeatable delay | Queueing and throttling distort timing |
| Grep match | Flags expected phrases | Phrase can exist in unrelated HTML/JavaScript |
| Grep extract | Pulls a value into a column | Extraction can capture the wrong occurrence |
| Error/timeout | Identifies incomplete exchanges | Not automatically proof of a vulnerability |

Use available match/extract settings to look for clear application markers such as `"updated":true` or `validation error`. Compare against a control response. Stop if the list is causing errors, state changes, or lockouts that invalidate your experiment.

## 11. Decoder and encoding reference

Decoder is for examining and transforming data. Send a selected value to Decoder, choose a decoding operation, inspect the result, and repeat only if another real encoding layer is present. Keep the original for comparison.

| Representation | Example | Meaning |
|---|---|---|
| URL encoding | `hello%20world` | Percent-encoded bytes |
| Form encoding | `hello+world` | Space represented as `+` in that context |
| Base64 | `aGVsbG8=` | Encoded `hello`; not encryption |
| Hex | `68656c6c6f` | Hexadecimal representation of bytes |
| HTML entity | `&lt;` | Browser-parsed representation of `<` |
| JSON escape | `\u003c` | JSON string representation of `<` |
| Hash | A fixed-size digest | Not reversible by “decode” |
| Encrypted value | Depends on scheme | Requires the right algorithm/key/context |

Example: `aGVsbG8%3D` first URL-decodes to `aGVsbG8=`, then Base64-decodes to `hello`. Reversing the order may fail or produce nonsense.

### Common mistakes

- Encoding an entire URL when only one parameter value should be encoded.
- Turning `%2F` into `%252F` by encoding twice unintentionally.
- Assuming a `+` is always a space outside form encoding.
- Treating Base64 or hex as a secrecy mechanism.
- Expecting a hash operation to decode an existing hash.
- Forgetting that a signed token becomes invalid if signed bytes change.

Inspector is convenient for structured parameter editing. Decoder is better when you want a visible, controlled chain of transformations. JWT uses Base64url rather than ordinary Base64; a JWT-aware tool avoids alphabet/padding confusion.

## 12. Comparer and meaningful response differences

1. Send a baseline response to Comparer.
2. Send the variation to Comparer.
3. Select both items.
4. Choose word or byte comparison.
5. Locate changed application fields rather than stopping at a length difference.

Good uses include comparing two users' responses, normal and malformed inputs, logged-in and logged-out states, or two versions of a header set.

Dynamic values such as timestamps, CSRF tokens, trace IDs and advertisements can dominate a diff. Compare relevant body fragments or make a clearly labelled analysis copy with known dynamic fields removed. Preserve the original evidence. Equal-length responses can contain different confidential fields; unequal lengths can mean nothing more than different timestamps.

## 13. Sequencer and token randomness

Sequencer evaluates statistical properties of samples that should be unpredictable. Candidate data includes fresh session identifiers or other random tokens from a controlled token-issuing endpoint.

### Workflow

1. Identify a request that genuinely causes a new token to be issued.
2. Send it to Sequencer.
3. Select the response cookie, form field, or custom location containing only that token.
4. Confirm that repeated requests yield fresh samples rather than the same cached value.
5. Collect an adequate sample at a rate suitable for the lab, or load a prepared token sample using the tool's supported options.
6. Review whether samples are comparable in length and representation.
7. Run analysis and inspect the report in context.

Several thousand samples can support more meaningful statistical testing than a handful, but the necessary size depends on the question and tests. Do not create thousands of real accounts or password resets merely to fill a sample.

### What the result does not prove

- A passing sample does not prove a cryptographically secure generator.
- A failing result may reflect a timestamp prefix or wrong extraction rather than a guessable secret.
- Randomness does not establish correct expiry, binding, invalidation, or server validation.
- A long token can be predictable; a token's visible character count is not its effective entropy.

Test lifecycle separately: can the token be reused, does it expire, is it tied to the correct user/action, and is it invalidated when expected?

## 14. Logger, Organizer, Inspector, and the event log

### Logger

Proxy HTTP history focuses on proxied client messages. Logger covers HTTP generated by Burp tools and extensions too. Use it when a session rule or extension might be changing a request, or when a Repeater send seems inconsistent with your expectation. Filter by tool and target and inspect the final sent message. Logger is not a substitute for durable evidence export.

### Organizer

Send useful messages to Organizer, annotate them, assign workflow status, and group them in collections where your version supports this. Suggested collections: baselines, access control, session lifecycle, confirmed issues, and false leads. Entries are copies for investigation, not live views that automatically track later Repeater edits. Community's lack of persistent project files still applies.

### Inspector

Use the side panel to view headers, parameters, cookies, selected data and request attributes. It can show decoded forms and re-encode edits. Check the resulting raw message so an automatic transformation does not become an unnoticed test variable. HTTP/2 pseudo-headers and protocol settings are especially useful here.

### Event log

Use operational logs for listener conflicts, connection failures, TLS negotiation problems and extension errors. “Could not connect” is an operational symptom, not an application vulnerability finding. Note the exact timestamp and affected destination.

## 15. Match and replace rules

These modify proxied messages automatically. They are useful for a fixed test header, a specific User-Agent, or a deliberate lab response rewrite.

1. Define the exact host in scope.
2. Open Proxy → Match and replace or the corresponding tool settings in your version.
3. Use the standard settings-based rule editor available in Community.
4. Choose the appropriate request/response header or body location.
5. Add a narrowly matched rule.
6. Restrict it to in-scope messages.
7. Test one request and verify the actual message.
8. Disable the rule when the experiment ends.

For a lab marker, add `X-Lab-Marker: gresium` using the header-add operation. This can help identify test traffic in your own server logs. It is a marker, not an authentication credential.

Rules run in order and can affect each other's inputs. A proxy rewrite does not automatically apply to Repeater or every extension-generated request; use the appropriate settings for that tool and verify via Logger. Script-mode match/replace is a Professional feature; Community supports the standard configuration mode.

## 16. Cookies, sessions, CSRF tokens, and macros

### Keep three stores distinct

- **Browser cookies:** maintained by the browser according to domain, path, expiry and browser policy.
- **Burp cookie jar:** maintained by Burp and used when session rules instruct tools to use it.
- **A captured request's Cookie header:** a snapshot that can become stale or remain tied to the wrong user.

Logging into the browser does not guarantee every old Repeater tab now carries the new session. Conversely, a broad cookie-jar rule can silently overwrite a deliberate unauthenticated or user-B test with user-A credentials.

### Fresh tokens

When a request fails with a CSRF or nonce error, obtain a fresh form/request normally and compare the token, session, and any workflow-dependent fields. Reusing a consumed token can make every variation fail for the same irrelevant reason.

### Session-handling rules and macros

Session rules can update cookies or parameters and invoke a predefined request sequence. A macro can obtain a fresh form token or perform a controlled test login. Configure Sessions settings with a narrowly scoped URL/tool rule, record the required request sequence, configure token extraction/dependencies, and verify the final outgoing request. Use the session tracer when diagnosing unexpected changes, then disable tracing when no longer needed.

Start manually before automating: a macro that refreshes the wrong account's session can invalidate your access-control experiment. Do not apply automatic login/session restoration during a test whose purpose is to check logout or expiry.

### Session lifecycle list

- [ ] New login rotates session identity where required.
- [ ] Logout invalidates server-side access, not just the browser cookie.
- [ ] Expiry is enforced server-side.
- [ ] A password reset invalidates prior tokens/sessions according to the design.
- [ ] CSRF tokens are checked, scoped and refreshed as intended.
- [ ] Tokens are not needlessly exposed in URLs or logs.
- [ ] Multiple browser tabs/users are not accidentally mixed in the test.

## 17. Authentication and access-control workflows

Authentication asks who you are. Authorization asks what that identity may do. A successful login is not evidence that every object and action has correct access control.

### Use controlled identities

Create user A, user B, and a test administrator if the lab provides one. Give each test user a distinct harmless document or profile value. Use separate browser profiles or clearly separated sessions. Label every saved request with its identity.

### Object-level authorization / IDOR / BOLA

1. As A, create or view A's test document.
2. Capture the document-read request and confirm it works.
3. Obtain B's document identifier through B's legitimate view.
4. Duplicate A's request and substitute only B's document identifier.
5. Keep A's session and check the actual sent credentials.
6. Inspect the response for B's distinctive test content.
7. Confirm the intended sharing policy before calling it a flaw.

An identifier being predictable is not itself a vulnerability. Returning or modifying another user's protected object without the required permission is the meaningful result.

### Access matrix

| Operation | Guest | A on A's object | A on B's private object | Test admin |
|---|---|---|---|---|
| Read public catalogue | Allow | Allow | Allow | Allow |
| Read private document | Deny | Allow | Deny | Depends on policy |
| Update private document | Deny | Allow | Deny | Depends on policy |
| Change account role | Deny | Deny | Deny | Allow if designed |
| Use administration endpoint | Deny | Deny | Deny | Allow |

Test both read and write operations on disposable lab objects. A blocked UI button is not the control; the server must enforce the rule.

### Authentication use cases

- Compare a valid login with deliberately invalid credentials for your test account.
- Inspect generic error handling without enumerating real users.
- Verify rate limiting using a small agreed sequence and check actual server behaviour.
- Confirm MFA is enforced across alternative documented login flows.
- Review reset-token expiry, single use and account binding with controlled accounts.
- Verify that sensitive actions require the intended current session or reauthentication.

### JWT checklist

Decode the header and claims, then inspect `sub`, `iss`, `aud`, `exp`, `nbf`, roles and application-specific fields as applicable. Encoding does not validate a signature. Editing a role in the payload normally breaks a correctly checked signature; a readable or editable token is not automatically vulnerable. Use a JWT-aware extension for lab signing/verification with known test keys, and verify how the server handles invalid or expired tokens. Do not paste real bearer tokens into public online decoders.

## 18. API, JSON, GraphQL, and WebSocket workflows

### REST / JSON

Capture a working API request and preserve its Authorization header, content type and JSON structure. In Repeater, vary one input at a time and compare both status and structured response fields.

Useful test dimensions:

- Object ID and tenant/workspace ID.
- Required versus optional field.
- String versus number versus boolean versus null.
- Empty array/object and small boundary values.
- Documented pagination limits.
- Allowed HTTP methods.
- Extra fields that should be ignored or rejected.
- Whether a read-only field can be changed through an update operation.

For a mass-assignment lab, test whether the server rejects a harmless unexpected property before experimenting with a security-sensitive test field. A property reflected in the response may still be ignored by the persistence layer; verify the resulting state.

### GraphQL

Identify the endpoint, the query or mutation, variables and operation name. JSON transport syntax and GraphQL syntax are separate layers. Use a minimal known operation, then inspect field-level authorization using your two accounts. A response can return HTTP 200 while its `errors` array reports failure. Introspection visibility alone is not automatically a security vulnerability. Avoid expensive nested queries; complexity/depth-limit testing belongs in a deliberately bounded lab.

### WebSockets

1. Use the browser to establish a legitimate connection through Burp.
2. Inspect the HTTP upgrade/handshake and its authentication context.
3. Open WebSockets history to inspect messages and direction.
4. Send a message to Repeater, where supported, and modify a harmless field.
5. Verify server-side authorization and resulting state.

WebSocket frames are not independent HTTP requests. A message may rely on an already authenticated connection, subscription state, earlier messages or a sequence number. An expired browser cookie does not by itself prove whether an existing socket remains authorised. JSON and binary protocols need different interpretation; do not blindly edit a binary frame as text.

### What Repeater does not simulate

It does not automatically reproduce browser localStorage, service workers, DOM processing, CORS enforcement, JavaScript-generated signatures, or every cookie policy. Use the browser and DevTools to validate client-side behaviour and reconstruct the application's actual state.

## 19. Injection and input-handling workflows

The useful question is how the application interprets input in a specific context. A large generic payload list often creates ambiguous errors. Start with a valid request, introduce a small diagnostic change, and identify a repeatable difference.

### XSS: reflected, stored, and DOM-based

1. Submit a unique plain marker such as `GRES_LAB_731` into a lab search or comment field.
2. Search the raw response and the browser's rendered DOM for the marker.
3. Identify the context: HTML text, attribute, JavaScript string, URL, or a client-side sink.
4. Check how context-relevant characters are encoded or rejected.
5. In an XSS training lab, use a minimal visible demonstration, such as the lab's prescribed alert, after understanding the context.
6. Confirm execution in the actual browser. Reflection in Burp alone is not execution.

Stored XSS needs a later view of the stored content; clean up the test record. DOM XSS can occur without the dangerous content appearing in the HTTP response, so inspect client-side sources/sinks and use DOM Invader. A generic `<script>` string may be inert in the actual context or blocked by browser policy.

### SQL injection

Use a dedicated SQL-injection lab. Capture a valid parameter, establish a stable response, then test a small syntax variation and a lab-specific pair of conditions expected to produce different results. Compare repeated controls and inspect error context. A single quote causing a 500 response is a lead, not proof of SQL execution. Avoid treating random errors or one delayed response as a confirmed finding. Use the Academy's topic-specific exercises for the actual database syntax rather than mixing database families into one list.

### Server-side template injection

In a dedicated template lab, compare a plain marker with a harmless arithmetic expression appropriate to the suspected engine, for example `{{7*7}}`. Check whether the server evaluates the expression, returns it literally, or rejects it. A result of `49` needs context: client-side processing or an unrelated value may explain it. Do not infer the template engine from one syntax probe. Further engine identification should follow the lab's instructions.

### Command-injection handling

In an authorised command-injection exercise, identify a parameter that reaches an operating-system operation and use the lab's bounded, non-destructive demonstration. Compare expected literal handling with unintended interpretation. Burp delivers and observes application messages; it is not itself a command shell, and an error does not prove command execution.

### Path traversal

Use a lab-controlled download endpoint and a harmless canary file created for the exercise. Keep the original filename request as a baseline, test how path components are normalised, and confirm whether the server escapes its intended directory. An error mentioning a filesystem path may be an information leak without being an arbitrary-file-read vulnerability. Avoid using operating-system secrets as proof when a dedicated canary establishes the same boundary failure.

### File uploads

Review filename, extension, multipart part Content-Type, actual content, size policy, storage location, download behaviour and who can access the result. Use harmless text/image files and disposable test records.

- Does an allowed image upload succeed?
- Are extension and content mismatches rejected coherently?
- Can another test user download a private upload?
- Is active content served under a safe type and disposition?
- Does the server rename files or trust a supplied path?
- Is a rejected file actually absent from storage?

Changing the MIME label in Burp does not change the underlying bytes. A file being stored is not the same as the server executing it.

### SSRF, XXE, and out-of-band behaviour

For SSRF labs, use an endpoint you control and server logs to determine whether a backend makes an unintended request. An ordinary redirect followed by your browser is different from a server-side fetch. For XXE, use a dedicated XML-processing lab and an innocuous controlled resource. Community has no integrated Burp Collaborator client; do not follow Pro-only OAST instructions as though they were included. A controlled lab callback service is a separate component and needs independent correlation.

### Duplicate and ambiguous parameters

An input such as `colour=red&colour=blue` can be interpreted as first value, last value, list, or an error depending on the framework. In a lab, compare the normal request with a duplicate and observe how each relevant layer handles it. Duplicate keys in JSON are also parser-dependent. One parser's behaviour does not prove what a downstream parser did.

## 20. Browser security: CSRF, CORS, clickjacking, and redirects

These tests need browser validation. Repeater can send headers and bodies that a normal web page may be unable to produce.

### CSRF

Use a harmless state change on your own lab account, such as changing a display name. Inspect anti-CSRF tokens, Origin/Referer checks, content-type requirements, cookie SameSite policy, and whether credentials are sent cross-site. First assess token handling in Repeater, then reproduce from a separate test origin in the browser if the lab calls for it.

Removing a CSRF token in Repeater and receiving 200 does not alone prove exploitable CSRF. The request must be feasible from an attacker's browser context with the victim's relevant credentials. Conversely, merely having a token field does not prove it is validated. Burp's built-in Generate CSRF PoC feature is Professional; a small manually written lab form can demonstrate browser behaviour in Community when the request format is browser-feasible.

### CORS

Inspect `Access-Control-Allow-Origin`, `Access-Control-Allow-Credentials`, preflight behaviour, and the browser's credential mode. In a lab, compare allowed and unapproved Origin values, then use a real separate-origin browser page to see whether JavaScript can read protected response content.

`Access-Control-Allow-Origin: *` alone is not a credentialed-data disclosure. Browsers do not allow the wildcard to authorise credentialed CORS reads. A custom Origin header in Repeater is only a server-response test, not proof of browser exploitation. CORS controls cross-origin reading; it is not a substitute for authentication and is not a universal CSRF defence.

### Clickjacking

Review CSP `frame-ancestors` and `X-Frame-Options`, then attempt to frame the lab page from a separate test origin. Check whether an authenticated, sensitive action can actually be framed and triggered under current browser cookie rules. Missing headers alone are not the full impact demonstration. Use Clickbandit for a harmless overlay proof where appropriate.

### Redirects

Find legitimate navigation parameters, such as an application's actual `returnUrl`, and compare a normal internal destination with a controlled external test destination. Inspect the first Location header and browser behaviour. An external redirect is not automatically an account takeover; the impact depends on how that redirect participates in login, trust or other flows.

### Security headers and browser policy

Review CSP, HSTS, content type, `nosniff`, referrer policy and cookie attributes together with application behaviour. A missing header can be a hardening gap without a demonstrated vulnerability. Removing a header in an intercepted response changes your local browser experiment; it does not show that the server is missing the header.

## 21. Business logic, races, and advanced topics

### Business logic

Burp is particularly useful when the UI enforces a rule that the server must independently enforce. Use a disposable lab cart, booking, voucher, or workflow.

Test questions include:

- Does the server calculate price and totals from its own trusted data?
- Are negative quantities and unsupported discounts rejected?
- Can a completed one-time action be repeated?
- Is the required approval or verification step enforced?
- Can one test tenant reference another tenant's objects?
- Do cancellation and refund operations check the correct current state?
- Does changing request order bypass an intended prerequisite?

Use small values and harmless test operations. Verify persisted results; a success message with no state change can be misleading.

### Race conditions

In a designated race lab, establish what one normal operation does, reset the lab state, then compare a small grouped parallel send with a sequential control. Repeater's group-send options can help coordinate requests. Confirm the final state and expected invariant, such as “one voucher may be used once”. A pair of 200 responses does not prove the invariant broke. Stop at the minimum demonstration and avoid repeated financial or destructive actions.

### OAuth and login redirects

Map the authorization request, redirect URI, state value, code exchange where visible, and final session. Use controlled accounts. Determine which parts occur in the browser and which are backend-to-backend and therefore absent from your proxy history. A readable authorization code is not proof it can be redeemed by another client; binding, expiry and PKCE matter.

### Cache behaviour

Inspect Cache-Control, Vary, Age and any application-specific cache status headers. Learn whether responses vary by identity or request header. Keep cache-key and poisoning exercises confined to an isolated lab because a shared cache changes what other users receive. A changed response in Repeater is not proof that another request will receive it from cache.

### HTTP request smuggling and protocol differences

These involve disagreement between HTTP-processing components and are sensitive to framing, HTTP version, connection reuse, and Burp's automatic message normalisation. Learn them in Academy labs after ordinary HTTP is clear. Record the exact protocol and connection settings; a raw text request displayed by Burp is not necessarily the byte sequence it sends. This guide does not turn a generic copied framing payload into a reliable test of an unknown stack.

### Insecure deserialization and other specialist topics

Burp can help locate encoded objects and compare how applications handle them, but decoding a blob is not evidence of unsafe deserialization. Use the dedicated lab and understand the format and code path before deeper testing. The same applies to prototype pollution, Web LLM features, and application-specific cryptography: the useful test follows the data flow and trust boundary, not a universal payload.

## 22. DOM Invader and Clickbandit

### DOM Invader

DOM Invader is preinstalled in Burp's built-in browser. Enable it using the browser's Burp extension controls, open DevTools, and use its tab for a client-side lab.

1. Establish normal page behaviour with instrumentation off.
2. Enable the relevant feature for the specific lab and reload.
3. Place a unique canary in the intended input source.
4. Inspect reported sinks and surrounding context.
5. Follow the source-to-sink path in JavaScript.
6. Confirm the result with a minimal browser demonstration.
7. Disable instrumentation when done and compare normal behaviour again.

Its capabilities include DOM-XSS investigation, web-message inspection, and specialist client-side tests such as prototype-pollution analysis. These features can actively probe pages; enable them deliberately. A controllable sink is a lead whose exploitability depends on context and sanitisation.

### Clickbandit

Open Burp's top-level menu → Burp Clickbandit, copy its script, and run it in the developer console of your lab page. Record a harmless click sequence and generate the overlay demonstration. Inspect and save the HTML, then validate it in the intended browser context. Test pages can execute recorded actions normally; use a harmless action and the tool's click-disabling option where needed.

Do not treat generated proof-of-concept HTML from an untrusted page as intrinsically safe. Review it before sharing or reopening. This is a local lab demonstration, not a reason to send deceptive links to real users.

## 23. Extensions and BApp Store

Install an extension when you can state the question it helps answer. More extensions can mean more traffic, transformations, memory use, and confusing results.

### Installation workflow

1. Open Extensions → BApp Store.
2. Find the extension and read its current description.
3. Confirm Community support, prerequisites and any paid-feature dependencies.
4. Inspect source/documentation and expected network activity.
5. Install one at a time.
6. Confirm it loads without errors.
7. Scope it to the test target and validate with a known baseline.
8. Disable it when no longer needed.

Manual installation from a trusted file is also supported. Java extensions and legacy Python/Jython extensions have different runtime requirements. Normal Python 3 is not a substitute for Jython when an extension explicitly requires Jython.

### Small useful extension list

| Extension | Useful for | How to begin | Important detail |
|---|---|---|---|
| [JWT Editor](https://portswigger.net/bappstore/26aaa5ded2f74beea19e2ed8345a93dd) | Inspecting/editing JOSE tokens and lab key operations | Send a JWT-bearing request to Repeater and inspect the added editor | Signing/encryption operations require the appropriate keys; an edited token is not automatically valid |
| [Autorize](https://portswigger.net/bappstore/f9bbac8c4acf4aefa4d7dc92a991af2f) | Replaying requests under a lower-privilege or unauthenticated context | First verify one manual two-account comparison, then configure the test identity | Creates extra requests; use read-only endpoints or disposable objects and verify every apparent finding |
| [Hackvertor](https://portswigger.net/bappstore/65033cbd2c344fbabe57ac060b5dd100) | Encoding and transformation chains | Start with a simple known conversion and compare output with Decoder | Review enabled features and transformations; keep an unmodified control request |

These are optional examples, not prerequisites. BApp entries and versions can change. Some extension output is heuristic: always confirm the original request, substituted credentials, actual response, and application policy manually.

### Other categories to look for

- JSON/XML formatting and message viewers.
- Additional application-specific authentication handling.
- API schema helpers.
- Request signing for your own documented API.
- Response comparison and annotation aids.
- Parameter discovery for tightly bounded labs.

Do not install every scanner-like BApp hoping it replaces a testing method. Extensions can read captured credentials and make requests under your session, so their operation matters.

## 24. Mobile apps, VPNs, virtual machines, and command-line clients

### HTB and `.htb` targets

1. Confirm the VPN is connected and the target route exists.
2. If required, add the supplied hostname-to-IP mapping in the machine where Burp resolves the target.
3. Browse using the intended hostname so the Host header and TLS hostname are appropriate.
4. Verify the proxy connection and target request in history.
5. Capture the inner tunnel traffic with Wireshark if the network path itself is uncertain.

A proxy is not a VPN. Browser → Burp and Burp → target are different legs. A hosts entry on the host OS may not affect Burp running inside a VM. A hosts entry also does not make a server certificate valid for the chosen name.

### VMs

`127.0.0.1` refers to the machine or network namespace in which the client runs. A browser in a guest VM cannot reach Burp on the host by pointing at the guest's loopback. Use the host address reachable from the guest and bind the listener narrowly to the required interface. NAT/bridged/host-only modes change which address is reachable.

### Mobile browser or app

Use a dedicated test device/emulator on a controlled network. Configure its HTTP proxy to the reachable Burp machine address and port, permit that connection, and install the relevant CA trust for the test environment. Start with the mobile browser before debugging an app. Mobile apps may ignore proxy settings, reject user-installed CAs, use pinning, or use a non-HTTP protocol. Ask for a developer-provided debug build and test trust configuration when available. CA installation alone is not a universal pinning solution.

Avoid binding a proxy listener to all interfaces by default. If a mobile test requires broader listening, choose the needed interface and network controls, then restore the local-only configuration afterwards.

### Command-line requests through Burp

```bash
curl --proxy http://127.0.0.1:8080 http://lab.example/
```

Replace `lab.example` with an actual permitted lab hostname. On older Windows PowerShell, use `curl.exe` to avoid the `curl` alias. Keep interception off so the command does not hang on a paused request.

For HTTPS, configure curl to trust an exported Burp CA in the format its TLS backend expects, for example a PEM CA file via `--cacert`. Do not assume a `.der` export is already PEM. Avoid making global TLS-verification disablement your setup method. A `NO_PROXY` environment setting can also bypass the proxy for selected hosts.

Tools such as an API client or test runner need their own proxy/CA configuration. Seeing browser traffic does not prove those tools are configured too.

## 25. Quick-reference lists

### “I want to…” tool list

| Goal | Start with |
|---|---|
| Capture a request created by the UI | Proxy HTTP history |
| Pause a request before it reaches the server | Proxy Intercept |
| Change a response before the browser sees it | Response interception |
| Re-send with one parameter changed | Repeater |
| Try a short prepared value list | Intruder |
| Decode a cookie value | Inspector or Decoder |
| Compare two responses | Comparer |
| Inspect token sample randomness | Sequencer |
| See an extension's outgoing HTTP | Logger |
| Collect promising requests | Organizer plus external exports |
| Inspect client-side sources/sinks | DOM Invader and DevTools |
| Build a lab clickjacking demonstration | Clickbandit |
| Restrict visible history | History filter |
| Configure automatic credential updates | Narrow session-handling rule |
| Measure packet loss or inspect DNS packets | Wireshark |

### HTTP method list

| Method | Typical use | Testing point |
|---|---|---|
| GET | Read a representation | Should not unexpectedly change sensitive state |
| HEAD | GET-style headers without response body | Check consistent authorization |
| POST | Create/process an action | Body, session, CSRF and replay handling |
| PUT | Replace a resource | Ownership and writable properties |
| PATCH | Partial update | Property-level permissions |
| DELETE | Remove a resource | Use disposable objects and confirm permissions |
| OPTIONS | Describe communication options/preflight | Advertised methods do not prove actual access |

A method name does not enforce semantics. Test only methods relevant to the application contract and lab. Avoid sending DELETE or state-changing requests as a generic discovery routine.

### Status-code list

| Code | Meaning to investigate |
|---|---|
| 200 | Response succeeded at HTTP level; inspect application result |
| 201 | Resource reportedly created; verify location/ownership |
| 202 | Accepted for later processing; final outcome still unknown |
| 204 | Success with no response body |
| 301 / 302 / 303 | Redirect; inspect Location and follow-up method |
| 307 / 308 | Redirect preserving method semantics |
| 400 | Invalid request or application validation |
| 401 | Authentication required/failed |
| 403 | Access refused; distinguish app and intermediary |
| 404 | Missing resource or intentional concealment |
| 405 | Method not allowed; inspect Allow if present |
| 409 | State conflict |
| 413 | Request/body too large |
| 415 | Unsupported content type |
| 422 | Unprocessable/validation failure |
| 429 | Rate limited; inspect Retry-After and stop/reassess |
| 500 | Server error; not automatically an injection finding |
| 502 / 503 / 504 | Gateway, availability or timeout issue |

### Request-header list

| Header | Why it matters |
|---|---|
| Host / HTTP/2 `:authority` | Virtual host and routing |
| Authorization | Bearer/basic/API authentication context |
| Cookie | Session and application state |
| Content-Type | How the server parses the body |
| Accept | Requested response format |
| Origin | Browser-origin checks and CORS |
| Referer | Navigation context; spelling is historically `Referer` |
| X-CSRF-Token / app equivalent | Anti-CSRF mechanism when implemented |
| User-Agent | Client metadata; not a reliable trust boundary |
| If-None-Match / If-Modified-Since | Conditional requests and cache behaviour |
| Range | Partial-content request behaviour |
| Idempotency-Key / app equivalent | Duplicate-operation handling where implemented |
| X-Forwarded-* / Forwarded | Proxy-supplied metadata; trust depends on architecture |

Do not add every header to every request. Use the ones the application actually uses, and test trust assumptions individually.

### Response-header list

| Header | What to inspect |
|---|---|
| Set-Cookie | Flags, scope, expiry and rotation |
| Location | Redirect destination |
| Content-Type | Browser/application interpretation |
| Content-Disposition | Inline display versus download behaviour |
| Cache-Control | Public/private/no-store policy relative to content |
| Vary | Which request fields affect cache selection |
| Age / ETag | Cache state and representation validation |
| Content-Security-Policy | Actual enforced directives and permitted sources |
| Content-Security-Policy-Report-Only | Monitoring policy; does not enforce blocking |
| Strict-Transport-Security | HTTPS persistence policy |
| X-Content-Type-Options | `nosniff` interpretation |
| X-Frame-Options / CSP frame-ancestors | Framing restrictions |
| Referrer-Policy | Cross-page referrer exposure |
| Access-Control-Allow-* | Cross-origin read policy |
| WWW-Authenticate | Authentication challenge |
| Retry-After | Retry delay/rate-limit instructions |

### Cookie-attribute list

- **Secure:** limits cookie sending to secure contexts under browser rules; it does not encrypt the value independently.
- **HttpOnly:** blocks ordinary JavaScript cookie access; it does not make XSS harmless.
- **SameSite:** affects cross-site cookie sending; Strict, Lax and None have different behaviour. None requires Secure in modern browsers.
- **Domain:** controls host/subdomain scope; omitting it normally creates a host-only cookie.
- **Path:** controls delivery paths; it is not a strong authorization boundary.
- **Expires / Max-Age:** influence browser retention; server-side expiry is a separate control.
- **`__Host-` prefix:** carries browser-enforced naming constraints in supporting browsers, including Secure, Path=/ and no Domain.

### Input-location checklist

- URL path segments.
- Query parameters.
- Form fields and hidden fields.
- JSON/XML properties.
- Multipart file content and metadata.
- Cookies and Authorization values.
- Headers the application actually reads.
- GraphQL variables and fields.
- WebSocket message fields.
- Browser URL fragment, postMessage and web storage for client-side testing.

The URL fragment after `#` is generally not sent as part of the HTTP request. Client-side code can read it and make further requests, so inspect it in the browser rather than expecting it in the raw request path.

### Manual test-variation list

- Unchanged baseline.
- Field omitted.
- Empty value.
- Whitespace-only value.
- Valid value at a documented boundary.
- One value just beyond that boundary.
- Wrong data type.
- Unknown field.
- Duplicate field.
- Own object versus another controlled user's object.
- Logged in versus logged out.
- Fresh versus expired/consumed token.
- First submission versus one permitted replay test.
- Expected step order versus one deliberately changed lab order.

## 26. Ready-to-use small lab payload lists

Each block is a short list of candidate values, normally one value per line for Intruder's simple-list input. Choose the correct insertion point and encoding first. These are diagnostic examples, not universal exploit lists.

### A. Numeric boundary values

```text
-1
0
1
2
10
100
```

Use the application's documented maximum and its immediate neighbours instead of automatically treating 100 as a meaningful limit. For quantity or money fields, use a disposable sandbox; a negative value can change state.

### B. String-value handling

```text
GRES_LAB_731
a
hello world
hello+world
hello%20world
Grës
```

The last three examples help investigate representation and character handling. Make sure Intruder is not encoding an already encoded value again. Test omitted and empty values manually so a blank line is not silently discarded by the list loader.

### C. JSON type matrix

Use these as separate complete body variations when the property is named `value`:

```json
{"value":"1"}
```

```json
{"value":1}
```

```json
{"value":true}
```

```json
{"value":null}
```

```json
{"value":[]}
```

```json
{"value":{}}
```

If Intruder replaces only a value, mark the whole value, including the original quotes where necessary. Replacing the characters inside `"1"` with `null` produces the string `"null"`, not JSON null.

### D. Harmless syntax/context markers

```text
GRES_LAB_731
'
"
<
>
&
```

Use one at a time to see validation and encoding. A quote causing an error is not confirmed SQL injection; angle brackets being reflected are not confirmed XSS. Interpret where the character went and how it was processed.

### E. Read-oriented method comparison

```text
GET
HEAD
OPTIONS
```

Use only on a known lab resource and account for application semantics. Add POST/PUT/PATCH/DELETE only when the lab specifically calls for them and the object is disposable.

### F. Documented content-type comparison

```text
application/json
application/x-www-form-urlencoded
multipart/form-data
text/plain
application/xml
```

This is a reference list, not a ready-made Intruder attack. Change both the body representation and Content-Type coherently. Multipart needs the matching boundary. A JSON body with a form Content-Type tests a mismatch, not a valid form request.

### G. Encoding pairs

| Literal value | Encoded candidate | What to compare |
|---|---|---|
| Space | `%20` | URL handling |
| Plus | `%2B` | Literal plus versus form space |
| Slash | `%2F` | Path/parameter normalisation |
| Percent | `%25` | Decode boundaries |
| Ampersand | `%26` | Literal data versus parameter separator |
| Equals | `%3D` | Literal data versus key/value separator |

Choose the relevant encoding layer. These are not interchangeable in URL paths, JSON strings, HTML, and form bodies.

### H. Small path list for your own lab

```text
/
/robots.txt
/sitemap.xml
/api/version
/health
```

These paths may not exist, may be intentionally restricted, or may have application-specific behaviour. Community discovery is best driven by links, observed requests and API documentation. A 200 response can be a soft-404 page. Do not expand this into indiscriminate discovery of unrelated hosts.

### I. Session test cases rather than guessed tokens

| Case | Source |
|---|---|
| Valid A session | A's legitimate lab login |
| Valid B session | B's legitimate lab login |
| No session | Remove credential explicitly |
| Expired session | Your controlled previously valid session |
| Invalid session | One clearly corrupted test value |
| Logged-out session | Capture before logout, replay after logout |

There is no need to guess real users' tokens to test these lifecycle properties.

## 27. Wordlist selection and external resources

The most effective first list is often the app's own known parameters, enum values, routes, schema fields and two test-object identifiers.

### Where lists come from

- Captured valid requests and normal responses.
- Application/API documentation supplied for the assessment.
- OpenAPI enum values and documented boundaries.
- JavaScript resources delivered by the lab.
- Topic-specific Academy exercises and cheat sheets.
- [SecLists](https://github.com/danielmiessler/SecLists), selecting only the category relevant to the authorised test.

SecLists is a large mixed repository, not a single file to load into Intruder. Some categories contain credentials or active payloads that are irrelevant to your task. Read the selected list before using it.

### How to use a list sensibly

1. State the hypothesis: for example, “this enum may accept an undocumented value”.
2. Choose the exact input location and current valid baseline.
3. Select five to twenty relevant values first.
4. Remove duplicates without changing meaningful case/whitespace.
5. Keep encoding consistent and include a valid control.
6. Estimate requests from the Intruder mode.
7. Check the target's permitted request rate and state effects.
8. Inspect full responses and confirm interesting cases in Repeater.
9. Expand only if the first results justify a broader test.

A million-item list does not solve an expired session, wrong insertion point, soft-404 response, or malformed JSON body.

## 28. A complete assessment workflow

### Phase 1: Establish a trustworthy baseline

Confirm the target and permission boundary, configure the proxy, scope the host, create controlled accounts, and record the normal workflow. Export the first successful representative request.

### Phase 2: Map functionality

Browse as guest and each test role. Inventory state-changing actions, object identifiers, sensitive reads, files, API routes and multi-step flows. Mark which operations should be public, owner-only or role-restricted.

### Phase 3: Choose a hypothesis

Pick one concrete question, such as “does the document-read endpoint check ownership?” Select the smallest request that can answer it, verify its baseline, and identify the one field or identity to change.

### Phase 4: Test and control

Use Repeater for individual variations and Intruder only for a short planned matrix. Keep the session and state current. Compare with controls. Check whether a session rule or extension changed your intended experiment.

### Phase 5: Validate browser or state effects

Use the actual browser for DOM execution, CORS, CSRF, clickjacking and cookie policy. Re-read the object or inspect a controlled server log for mutations and callbacks. A raw response is one piece of the evidence.

### Phase 6: Record the smallest reproducible result

Save the baseline, variation, response and final state. Explain the intended security rule, the observed failure, and a practical correction. Remove incidental cookies and unrelated records from the shared copy.

### Phase 7: Clean up and close

Delete disposable test data when appropriate, disable match/replace and active extensions, restore proxy/listener settings, stop local servers, export remaining work, and close the test browser. Keep the raw private evidence according to your own retention needs.

## 29. Troubleshooting decision tables

### Nothing is intercepted

| Check | Why it matters |
|---|---|
| Is traffic visible in HTTP history? | If yes, proxying works; interception rules may just be off |
| Is Intercept on for the intended message type? | Requests and responses have separate rules |
| Does a new built-in-browser request appear? | Separates Burp operation from external-browser setup |
| Is the listener running on the selected port? | Another tool may already use 8080 |
| Are table filters hiding the host? | Hidden traffic can be mistaken for absent traffic |
| Is the page cached or controlled by a service worker? | Not every UI update creates a network request |
| Does localhost bypass the proxy? | Loopback behaviour differs between browsers |
| Is the program actually using HTTP proxy settings? | Some apps ignore them or use different protocols |

### HTTPS problem

| Symptom | Investigate |
|---|---|
| Unknown CA in external browser | Import the right Burp CA into the right trust store |
| Old CA trusted, new instance fails | Certificate may belong to another Burp installation |
| Browser works, mobile app fails | App trust policy, pinning or proxy support |
| TLS negotiation fails upstream | Protocol/cipher compatibility, client certificate, target state |
| TLS destination passes through but no HTTP is readable | Passthrough intentionally skips decryption |

### Repeater differs from browser

Check the actual destination, credentials, fresh token, request body, content type, redirect settings, session rules, preceding workflow steps, browser-generated signatures, and whether the browser followed more requests. Compare Logger's final sent request rather than only your editor's intended request.

### Intruder results all look identical

Check for expired login, wrong payload position, all responses redirecting to login, a stale CSRF token, malformed bodies, soft-404 pages, or the app simply ignoring the field. Inspect a few raw requests before enlarging the list. Community throttling is expected; do not confuse it with server-side rate limiting.

### Target won't resolve or connect

Check the hostname mapping in the machine running Burp, the VPN route, target startup status, scheme, port and virtual-host name. A connection timeout is not an application rejection. An HTTP 403 proves that some HTTP component answered; it may still be an intermediary rather than the application.

### Unexpected extra requests

Look for redirects, browser background resources, service workers, macros, session validation, extensions, retries and active DOM instrumentation. Scope and disable components one at a time until the origin of the extra traffic is clear.

## 30. Productivity tips and common mistakes

### Useful habits

- Keep interception off for browsing; turn it on for a specific experiment.
- Name Repeater tabs by identity, feature and hypothesis.
- Keep one untouched baseline per important feature.
- Use notes/highlights and export evidence continuously.
- Right-click messages to move between tools instead of retyping them.
- Use Inspector for parameter edits, then verify the raw result.
- Filter history by one host/action before reading individual rows.
- Compare response semantics, not just status and byte count.
- Use the event log for operational problems and Logger for actual outgoing HTTP.
- Check Settings → Hotkeys for your platform's shortcuts rather than assuming every tutorial's keys apply.
- Use a temporary lab browser/profile and minimal extensions.
- Include your test marker in your own server logs where useful.

### Errors that waste the most time

| Mistake | Better habit |
|---|---|
| Editing several unrelated fields | Change one variable and keep a control |
| Treating 200 as success | Inspect body and persisted state |
| Treating a long response as a finding | Identify the protected content or actual effect |
| Sending huge lists first | Prove the input and session work with a tiny set |
| Trusting local UI changes | Test the underlying server operation |
| Forgetting hidden automatic rules | Check Logger and disable transformations for controls |
| Mixing A/B sessions | Label identities and inspect sent credentials |
| Treating scope as a network block | Configure each active tool and rule explicitly |
| Using Repeater as browser proof | Validate browser-dependent behaviour in-browser |
| Closing Community without exports | Save important messages and notes before closing |
| Copying old Options/Extender screenshots literally | Translate to current Settings/Extensions layout |

## 31. Practical exercises

### Exercise 1: Capture and replay a local request

1. Create a new folder containing only a harmless `hello.txt` file.
2. Open a terminal in that folder and run:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

3. In Burp's built-in browser, visit `http://127.0.0.1:8000/hello.txt`.
4. Find the GET in HTTP history and send it to Repeater.
5. Send unchanged and confirm the file content.
6. Duplicate the request and change the path to a nonexistent file.
7. Compare the successful and missing-file responses in Comparer.
8. Save both pairs and stop the server with Ctrl+C.

Run Burp and the browser in the same machine context as the loopback server for this exact example. If Python is invoked as `python3` or `py` on your system, use that command. The built-in HTTP server is a simple local exercise server, not a production deployment.

### Exercise 2: Observe request editing

Using a lab search form, capture a request containing `q=GRES_LAB_731`. Send the original to Repeater, then intercept a new browser request and change only the search text. Compare what appears in the UI, history, and Repeater. Explain why changing a past Repeater request does not retroactively change the browser's earlier action.

### Exercise 3: Tiny Intruder experiment

Use a disposable lab endpoint with a documented numeric input. Clear payload positions and mark only that value. Test `0`, `1`, `2`, `-1`, and `abc`. Keep a valid baseline, inspect every response, and classify each as valid, validation failure, authentication failure or unexpected behaviour. Confirm one interesting variation manually.

### Exercise 4: Two-account access control

Create one private object as A and another as B. Capture both legitimate reads. Keep A's credentials and change only the object ID to B's. Verify which object data is returned and whether sharing policy permits it. Repeat after removing credentials. Save an identity-labelled matrix, not just screenshots of status codes.

### Exercise 5: Encoding chain

Decode `aGVsbG8%3D` in Decoder using the correct order. Recreate the original by applying the inverse operations in reverse order. Then compare a literal `+`, `%2B`, and a form-space `+` in a controlled input. Explain which layer interprets each representation.

### Exercise 6: Session lifecycle

Log into a lab account and save a successful authenticated read. Log out normally, replay the saved request, and inspect the outcome. Ensure no session rule or macro silently logs you in again. Repeat with the app's stated expiry conditions if the lab supports them.

### Exercise 7: API type validation

Use the JSON matrix in section 26 on a disposable lab field. Keep correct JSON syntax and compare how the server handles strings, numbers, booleans, null, arrays and objects. Check the resulting stored state for accepted updates. Do not label coercion as a vulnerability unless it violates a meaningful rule.

### Exercise 8: Browser-versus-Repeater distinction

In a CORS or CSRF Academy lab, first inspect the relevant server response in Repeater. Then reproduce the intended browser scenario from the lab's separate origin. Record which part only the browser can establish: credential sending, cross-origin readability, cookie policy or action feasibility.

### Exercise 9: DOM and response distinction

Use a DOM-XSS Academy lab. Track a unique marker in the URL, network response and live DOM. Enable DOM Invader and inspect the relevant sink. Explain why an input can reach the DOM without appearing in the server's response body.

### Exercise 10: Token inspection

Use a lab JWT with a known structure. Decode its header and claims without changing it. Inspect expiry and identity. Make one harmless claim change and observe whether the server rejects the now-invalid token. Explain why decoding and signature verification are different operations.

### Exercise 11: Multi-step workflow

Capture a harmless two-step action in a logic lab. Replay the sequence in order, then test one step without its prerequisite after resetting state. Verify the final state. If a token is dynamic, update it manually before experimenting with macros.

### Exercise 12: Small race lab

Use a designated Academy race exercise with disposable state. Record the sequential baseline, reset, then send a small Repeater group in parallel. Inspect final state and compare with the intended one-use rule. Record protocol and group settings so the result can be reproduced.

## 32. Evidence, saving work, and reporting

### Community saving strategy

Community does not save/reopen complete persistent Burp project files. Do not rely on a temporary directory as a recovery plan. Before ending a session:

- Save/copy representative raw requests and responses using the tool's available export/context actions.
- Record actual target, port, TLS setting, HTTP version, identity and relevant settings.
- Save your own notes, access matrix and conclusions outside the temporary project.
- Export configuration where available; configuration is not the captured traffic.
- Include browser screenshots only when they demonstrate a browser effect.
- Keep session secrets in a private evidence copy and redact shared copies.

An XML/message export, a copied request, or an Organizer entry is not the same as a complete reopenable project. Do not claim it preserves every tab, state and setting.

### Finding template

```text
Title: User A can read user B's private lab document
Target and feature: Exact test host and document-read endpoint
Expected rule: Only the owner may read this private object
Prerequisites: Two controlled users and one private object each
Baseline: A reads A's object successfully
Variation: A's session requests B's known object ID
Observed result: B's unique harmless content is returned
Evidence: Redacted raw request/response and object ownership proof
Impact: Cross-user private-document disclosure
Limits: Only the tested endpoint and object type were confirmed
Suggested fix: Enforce object-level authorization server-side
```

For a negative result, say “this variation did not demonstrate the issue under these conditions”. That is more accurate than declaring the entire application secure. For an operational failure, report the connection/TLS/session problem separately from vulnerability conclusions.

## 33. Official documentation and learning paths

### Product and tool documentation

- [Community download and edition comparison](https://portswigger.net/burp/communitydownload).
- [Desktop documentation](https://portswigger.net/burp/documentation/desktop).
- [Tool index](https://portswigger.net/burp/documentation/desktop/tools).
- [Proxy](https://portswigger.net/burp/documentation/desktop/tools/proxy).
- [Target](https://portswigger.net/burp/documentation/desktop/tools/target).
- [Repeater](https://portswigger.net/burp/documentation/desktop/tools/repeater).
- [Repeater group sending](https://portswigger.net/burp/documentation/desktop/tools/repeater/send-group).
- [Intruder attack types](https://portswigger.net/burp/documentation/desktop/tools/intruder/configure-attack/attack-types).
- [Decoder](https://portswigger.net/burp/documentation/desktop/tools/decoder).
- [Comparer](https://portswigger.net/burp/documentation/desktop/tools/comparer).
- [Sequencer](https://portswigger.net/burp/documentation/desktop/tools/sequencer).
- [Logger](https://portswigger.net/burp/documentation/desktop/tools/logger).
- [Organizer](https://portswigger.net/burp/documentation/desktop/tools/organizer).
- [Inspector](https://portswigger.net/burp/documentation/desktop/tools/inspector).
- [Match and replace](https://portswigger.net/burp/documentation/desktop/tools/proxy/match-and-replace).
- [Session handling and macros](https://portswigger.net/burp/documentation/desktop/settings/sessions).
- [External browser CA installation](https://portswigger.net/burp/documentation/desktop/external-browser-config/certificate).
- [HTTP/2 support](https://portswigger.net/burp/documentation/desktop/http2).
- [DOM Invader](https://portswigger.net/burp/documentation/desktop/tools/dom-invader).
- [Clickbandit](https://portswigger.net/burp/documentation/desktop/tools/clickbandit).
- [Installing extensions](https://portswigger.net/burp/documentation/desktop/extend-burp/extensions/installing).
- [BApp Store](https://portswigger.net/bappstore).

### Free learning and lab links

- [Web Security Academy](https://portswigger.net/web-security).
- [All Academy topics](https://portswigger.net/web-security/all-topics).
- [All labs](https://portswigger.net/web-security/all-labs).
- [Learning paths](https://portswigger.net/web-security/learning-paths).
- [Authentication](https://portswigger.net/web-security/authentication).
- [Access control](https://portswigger.net/web-security/access-control).
- [API testing](https://portswigger.net/web-security/api-testing).
- [GraphQL](https://portswigger.net/web-security/graphql).
- [WebSockets](https://portswigger.net/web-security/websockets).
- [XSS](https://portswigger.net/web-security/cross-site-scripting).
- [SQL injection](https://portswigger.net/web-security/sql-injection).
- [CSRF](https://portswigger.net/web-security/csrf).
- [CORS](https://portswigger.net/web-security/cors).
- [Clickjacking](https://portswigger.net/web-security/clickjacking).
- [JWT](https://portswigger.net/web-security/jwt).
- [Business logic](https://portswigger.net/web-security/logic-flaws).
- [Race conditions](https://portswigger.net/web-security/race-conditions).
- [File uploads](https://portswigger.net/web-security/file-upload).
- [Path traversal](https://portswigger.net/web-security/file-path-traversal).
- [SSRF](https://portswigger.net/web-security/ssrf).
- [XXE](https://portswigger.net/web-security/xxe).
- [Server-side template injection](https://portswigger.net/web-security/server-side-template-injection).
- [Command injection](https://portswigger.net/web-security/os-command-injection).
- [OAuth](https://portswigger.net/web-security/oauth).
- [HTTP request smuggling](https://portswigger.net/web-security/request-smuggling).
- [Web cache poisoning](https://portswigger.net/web-security/web-cache-poisoning).
- [Insecure deserialization](https://portswigger.net/web-security/deserialization).
- [Prototype pollution](https://portswigger.net/web-security/prototype-pollution).

### Suggested order

Learn capture, HTTP, scope and Repeater first. Then practise access control, sessions, basic input handling and APIs. Add small Intruder tests, Comparer and Decoder as needed. Move to browser-origin behaviour, DOM analysis, business logic and specialist protocol topics once you can explain the baseline request and the security rule being tested. Some Academy exercises or convenience features assume Professional; read each lab's requirements and distinguish the underlying manual test from paid automation.

---

<div align="center">

**Author | Gresa Hisa**

</div>
