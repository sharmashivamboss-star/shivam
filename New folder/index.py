import phonenumbers
from phonenumbers import geocoder
import time, random

def start_phone_tracer(target):
    print(f"[+] PhoneTracer v2.1 - OSINT")
    print(f"[*] Target: {target}")
    print(f"[*] Initiating trace ...")
    try:
        p = phonenumbers.parse(target, None)
        r = geocoder.description_for_number(p, "en")
        print(f"[=] Location: {r}")
        print(f"[+] Trace complete")
    except Exception as e:
        print(f"[!] Error: {e}")

# Call the function with the phone number
if __name__ == "__main__":
    start_phone_tracer("+91-7770804281")