# VulnVMa: Web Enumeration and Information Disclosure Lab

A practical security assessment of a deliberately vulnerable web application running in VirtualBox, using Kali Linux, Nmap, Gobuster, cURL, and Burp Suite.

> **Documentation note:** This write-up was reconstructed from saved lab notes. Original scan outputs, screenshots, and complete HTTP exchanges are unavailable. Findings are limited to the recorded observations.

## 1. Overview

The objective was to enumerate exposed services, discover web application endpoints, and identify information disclosure within a controlled lab environment.

The saved notes document four captured flags: **2, 4, 5, and 6**. They were obtained through endpoint enumeration, HTML source inspection, an exposed configuration page, and inspection of a login response.

The available evidence supports information disclosure findings. It does not establish remote code execution, a successful authentication bypass, or full system compromise.

## 2. Lab Environment

| Component | Details |
|---|---|
| Target | VulnVMa |
| Target IP | `192.168.1.233` |
| Assessment machine | Kali Linux |
| Virtualization | VirtualBox |
| Web application | Travel Blog |
| Tools | Nmap, Gobuster, cURL, Firefox, Burp Suite Community Edition |

All testing described here took place against the designated lab target.

## 3. Reconnaissance

Service enumeration began with:

```bash
nmap -sV -sC 192.168.1.233
```

The command uses service-version detection (`-sV`) and Nmap’s default scripts (`-sC`).

The saved notes recorded the following services:

| Port | Service | Recorded version |
|---|---|---|
| 21/TCP | FTP | vsftpd 3.0.5 |
| 22/TCP | SSH | OpenSSH 8.9p1 |
| 80/TCP | HTTP | Apache 2.4.52 |

The HTTP service hosted the Travel Blog application and became the primary focus of the assessment.

Service banners identify potential areas for investigation, but version strings alone do not prove that a service is vulnerable.

### FTP observation

The original notes described the FTP service as configured for anonymous access, but also recorded that the login attempt failed.

Without the original scan output or a successful anonymous session, **anonymous FTP access remains unconfirmed**. It is therefore recorded as an observation rather than a demonstrated vulnerability.

## 4. Web Enumeration

### 4.1 Inspecting `robots.txt`

The application’s `robots.txt` file was requested using:

```bash
curl http://192.168.1.233/robots.txt
```

The notes record that this file exposed endpoint information and a flag.

A `robots.txt` file provides instructions to cooperative web crawlers. Its entries remain publicly readable and do not prevent direct access to the listed paths.

The flag associated with this stage is recorded as **Flag 2**.

### 4.2 Discovering directories

Directory enumeration was performed with:

```bash
gobuster dir \
  -u http://192.168.1.233 \
  -w /usr/share/wordlists/dirb/common.txt
```

The saved notes list:

```text
/css
/images
/js
/pages
/4dm1n
```

They also reference PHP information or configuration content. A later manual observation records the configuration page at `/Config/`; the exact relationship between these discoveries cannot be verified from the retained notes.

The `/4dm1n/` directory was selected for further investigation because it appeared to contain an administrative interface.

## 5. Findings

### 5.1 Flag exposed through `robots.txt`

**Recorded location:**

```text
http://192.168.1.233/robots.txt
```

The file disclosed application paths and a flag to an unauthenticated visitor.

**Security significance**

Publicly accessible metadata can reveal resources that are not linked through the application’s normal navigation. If a sensitive resource is listed, its security must still depend on authentication and authorization.

**Remediation**

- Remove secrets and sensitive content from public metadata.
- Apply access controls to protected resources.
- Review publicly accessible files for unintended disclosures.

### 5.2 Sensitive information in an HTML comment

**Recorded location:**

```text
http://192.168.1.233/4dm1n/
```

Viewing the page source revealed **Flag 4** inside an HTML comment.

**Security significance**

HTML comments are delivered to the browser even when they are not displayed on the page. Anyone who can retrieve the page can inspect them.

This demonstrates disclosure of information embedded in client-facing HTML. It does not demonstrate access to server-side source files.

**Remediation**

- Keep secrets out of HTML, JavaScript, and other browser-delivered content.
- Remove sensitive development notes before deployment.
- Require appropriate authentication and authorization for administrative functionality.

### 5.3 Exposed configuration information

**Recorded location:**

```text
http://192.168.1.233/Config/
```

The notes describe an accessible PHP configuration page containing **Flag 5**, along with system or environment information.

The exact output was not retained, so individual configuration fields and their sensitivity cannot be independently confirmed.

**Security significance**

Diagnostic pages can provide useful reconnaissance information, such as software versions, filesystem paths, and runtime settings. The impact depends on the actual data exposed.

**Remediation**

- Remove diagnostic pages from production deployments.
- Restrict necessary diagnostics to authorized administrators.
- Check diagnostic output for secrets and review whether any exposed credentials require rotation.

### 5.4 Flag disclosed in a login response

**Recorded location:**

```text
http://192.168.1.233/4dm1n/
```

Firefox was configured to send application traffic through Burp Suite. After submitting arbitrary credentials, inspection of the HTTP POST response revealed **Flag 6**.

**Security significance**

The recorded response exposed a flag during a login attempt. This supports an information disclosure finding.

The saved notes do not show that the credentials were accepted, that an authenticated session was created, or that administrative access was obtained. An authentication bypass is therefore not claimed.

**Remediation**

- Ensure unsuccessful login responses contain no sensitive values.
- Enforce authentication and authorization before returning protected data.
- Review both successful and unsuccessful authentication responses for unintended disclosures.

## 6. Captured Flags

| Flag | Recorded value | Recorded discovery |
|---|---|---|
| 2 | `930f04eb6ff0eb8664b2157dd2aa048c6` | `robots.txt` |
| 4 | `337651bfdec655e80334648eae68ac3c` | HTML comment in `/4dm1n/` |
| 5 | `88615e277ae89ad96a4a365a9a854740` | Configuration page at `/Config/` |
| 6 | `0b318d8bf0d5b38c6d38ede5e2af71c3` | Login POST response inspected in Burp Suite |

Flags 1 and 3 were not documented as captured. The original notes describe them as absent or unnecessary for the build used, but that could not be verified.

## 7. Assessment Limitations

The retained material does not include:

- Original Nmap or Gobuster output.
- Complete HTTP requests, responses, or status codes.
- Screenshots of the discoveries.
- A confirmed target release or build identifier.
- Evidence of successful anonymous FTP access or authentication bypass.

Formal severity ratings are omitted because the available notes do not establish the full impact of each disclosure.

## 8. Lessons Learned

This lab demonstrated the value of combining automated enumeration with manual inspection:

- **Service enumeration** helped identify the available attack surface.
- **Directory discovery** revealed an administrative endpoint.
- **HTML source inspection** exposed content hidden from the rendered page.
- **HTTP response inspection** revealed information returned during a login attempt.

It also highlighted the importance of precise reporting. Discovering an admin path does not establish administrative access, and finding a flag in a response does not automatically establish an authentication bypass.

For future assessments, preserving command output and relevant HTTP exchanges would make each finding easier to reproduce and validate.

## 9. Conclusion

The saved notes document four captured flags and several examples of information disclosure within the VulnVMa lab.

The assessment provided practice in service enumeration, web content discovery, source inspection, and HTTP traffic analysis. Its findings show how publicly accessible files, HTML comments, diagnostic pages, and application responses can expose information beyond what is visible through normal browsing.

---

<div align="center">

**Author | Gresa Hisa**

</div>
