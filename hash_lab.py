"""
Password Hashing Lab
Why fast hashes (MD5, SHA-256) are a bad choice for storing passwords,
and how slow, salted hashes (PBKDF2, scrypt) raise the cost of guessing.

Standard library only. Runs locally on your own machine, hashes only
the sample password below. Not a cracking tool.
"""
import hashlib
import os
import time

PASSWORD = b"correct horse battery staple"   # sample only, not a real password
SPACE_8_LOWER = 26 ** 8                        # all 8-letter lowercase passwords


def benchmark(name, fn, runs):
    """Return how many hashes per second this machine computes (1 CPU core)."""
    start = time.perf_counter()
    for _ in range(runs):
        fn()
    elapsed = time.perf_counter() - start
    rate = runs / elapsed
    print(f"{name:<28}{rate:>16,.1f} hashes/sec")
    return rate


def human_time(seconds):
    for unit, size in (("years", 31_536_000), ("days", 86_400), ("hours", 3_600),
                       ("minutes", 60)):
        if seconds >= size:
            return f"{seconds / size:,.1f} {unit}"
    return f"{seconds:,.2f} seconds"


def main():
    salt = os.urandom(16)
    algos = [
        ("MD5 (fast, unsafe)",
         lambda: hashlib.md5(PASSWORD).digest(), 300_000),
        ("SHA-256 (fast, unsafe)",
         lambda: hashlib.sha256(PASSWORD).digest(), 300_000),
        ("PBKDF2-HMAC-SHA256 600k",
         lambda: hashlib.pbkdf2_hmac("sha256", PASSWORD, salt, 600_000), 3),
    ]
    if hasattr(hashlib, "scrypt"):
        algos.append(("scrypt (N=2^14, r=8, p=1)",
                      lambda: hashlib.scrypt(PASSWORD, salt=salt, n=2**14, r=8, p=1), 10))
    else:
        print("[skip] hashlib.scrypt not available in this Python build\n")

    print("== Speed: more hashes/sec = easier for an attacker to guess ==")
    rates = {name: benchmark(name, fn, runs) for name, fn, runs in algos}

    print("\n== Time to try every 8-letter lowercase password (1 CPU core) ==")
    print(f"Search space: {SPACE_8_LOWER:,} candidates")
    for name, rate in rates.items():
        print(f"{name:<28}{human_time(SPACE_8_LOWER / rate):>20}")
    print("Note: GPUs are far faster than one CPU core, so real attackers do better.")

    print("\n== Salt effect: same password, different stored hashes ==")
    print("MD5, no salt  :", hashlib.md5(PASSWORD).hexdigest())
    print("MD5, no salt  :", hashlib.md5(PASSWORD).hexdigest(), "(identical = easy to spot reuse)")
    for _ in range(2):
        s = os.urandom(16)
        print("PBKDF2 + salt :", hashlib.pbkdf2_hmac("sha256", PASSWORD, s, 100_000).hex()[:32] + "...")


if __name__ == "__main__":
    main()

