# SQL Injection Auth Bypass — "Injectics"

**Platform:** TryHackMe (Injectics) · **Vuln:** SQLi login bypass behind client-side filtering

## Target
Admin login, known user `superadmin@injectics.thm`. Classic bypasses:
```
' OR '1'='1'-- -
admin@injectics.thm'-- -
' OR 1=1#
```

## Key insight — filter + payload position
- Client-side filter blocks `OR`, `UNION`, `'`, `"` → defeat it in **Burp Intruder**
  with payload processing rule **"URL-encode all characters."**
- Payload belongs on the **username** field, not the password field.
- Simple list payload type; compare response lengths for the outlier.

## Debug trail
All Intruder responses returning "Invalid email or password" with equal lengths =
filter still eating the payload, or wrong field. The real breakthrough came from
`/mail.log` on the target (check it for the intended path).

---

<div align="center">

**Author / Gresa Hisa**

</div>
