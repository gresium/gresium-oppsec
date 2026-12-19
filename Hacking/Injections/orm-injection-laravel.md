# Blind ORM Injection — Laravel / Eloquent

**Platform:** TryHackMe · **Vuln:** raw ORM query (`whereRaw()`) with unsanitized `email` param

## Confirm (time-based blind)
```
a' OR SLEEP(5)-- -
```
A 5s delay + changed page source confirms injection.

## Extract (boolean-based)
```
1' OR '1'='1
```
Dumps admin records. Watch quote placement — `'1' OR 1=1` broke the query syntax;
the surrounding quotes must match how the raw query is built.

## Leak server path (debug crash)
Pass an **array** to trigger a Laravel debug stack trace that exposes `DOCUMENT_ROOT`:
```
email[]=test
```

## ORDER BY injection (via `sort` param)
```
name->"%27)) LIMIT 10#     (URL-encode for a reverse proxy)
```

## Notes
- Accessed via reverse-proxy URLs (MacBook, not AttackBox) → everything URL-encoded.
- Vulnerable Eloquent method: `whereRaw()`.
- Session cookie: `laravel_session` (via DevTools).
- General ORM trivia: Hibernate is the ORM for Spring.

---

<div align="center">

**Author / Gresa Hisa**

</div>
