"""
hashing_examples.py
--------------------
Code Examples: Hashing Algorithms in Python
Week 2 – Task 4 | Cybersecurity Internship

Demonstrates:
  1. SHA-256 / SHA-512 hashing (file integrity, data verification)
  2. MD5 vs SHA-256 comparison (why MD5 is insecure)
  3. Avalanche effect (tiny input → huge hash change)
  4. bcrypt password hashing + verification
  5. HMAC (keyed hash for message authentication)
  6. Practical: file integrity checker

Author: Harshit | June 2025
"""

import hashlib
import hmac
import os
import time

# bcrypt is optional — install with: pip install bcrypt
try:
    import bcrypt
    BCRYPT_AVAILABLE = True
except ImportError:
    BCRYPT_AVAILABLE = False
    print("[!] bcrypt not installed. Run: pip install bcrypt")
    print("[!] Skipping bcrypt demos.\n")


SEP  = "=" * 62
SEP2 = "-" * 62


# ─────────────────────────────────────────────────────────────
# 1. SHA-256 and SHA-512
# ─────────────────────────────────────────────────────────────
def demo_sha():
    print(f"\n{SEP}")
    print("  DEMO 1: SHA-256 and SHA-512")
    print(SEP)

    messages = ["Hello, World!", "Cyber Security", "Harshit"]

    for msg in messages:
        sha256 = hashlib.sha256(msg.encode()).hexdigest()
        sha512 = hashlib.sha512(msg.encode()).hexdigest()
        print(f"\n  Input   : '{msg}'")
        print(f"  SHA-256 : {sha256}")
        print(f"  SHA-512 : {sha512[:64]}...")
        print(f"  SHA-256 bits : {len(sha256)*4} | SHA-512 bits : {len(sha512)*4}")

    print(f"\n  {'Key point':─<54}")
    print("  SHA-256 always produces a 64-char hex = 256-bit output.")
    print("  SHA-512 always produces a 128-char hex = 512-bit output.")
    print("  Output length is FIXED regardless of input length.")


# ─────────────────────────────────────────────────────────────
# 2. MD5 vs SHA-256 — speed and security comparison
# ─────────────────────────────────────────────────────────────
def demo_md5_vs_sha256():
    print(f"\n{SEP}")
    print("  DEMO 2: MD5 vs SHA-256 — Speed and Security")
    print(SEP)

    test = "The quick brown fox jumps over the lazy dog"
    iterations = 100_000

    # MD5 speed
    start = time.perf_counter()
    for _ in range(iterations):
        hashlib.md5(test.encode()).hexdigest()
    md5_time = (time.perf_counter() - start) * 1000

    # SHA-256 speed
    start = time.perf_counter()
    for _ in range(iterations):
        hashlib.sha256(test.encode()).hexdigest()
    sha_time = (time.perf_counter() - start) * 1000

    md5_hash  = hashlib.md5(test.encode()).hexdigest()
    sha_hash  = hashlib.sha256(test.encode()).hexdigest()

    print(f"\n  Input: '{test[:40]}...'")
    print(f"\n  {'Algorithm':<12} {'Output':<36} {'Bits':<8} {'100k hashes'}")
    print(f"  {SEP2}")
    print(f"  {'MD5':<12} {md5_hash:<36} {'128':<8} {md5_time:.1f} ms")
    print(f"  {'SHA-256':<12} {sha_hash[:32]+'...':<36} {'256':<8} {sha_time:.1f} ms")

    print(f"\n  ❌  MD5 is broken:")
    print("      - Collision attacks are practical (two different inputs → same hash)")
    print("      - Entire MD5 rainbow tables exist online")
    print("      - 2004: Xiaoyun Wang published first MD5 collision")
    print(f"\n  ✅  SHA-256 is secure:")
    print("      - No known collision attacks")
    print("      - Used by Bitcoin, TLS, code signing, git commits")


# ─────────────────────────────────────────────────────────────
# 3. Avalanche Effect
# ─────────────────────────────────────────────────────────────
def demo_avalanche():
    print(f"\n{SEP}")
    print("  DEMO 3: Avalanche Effect")
    print(SEP)
    print("  One character change → completely different hash\n")

    pairs = [
        ("password",  "Password"),
        ("hello",     "hellp"),
        ("Harshit",   "harshit"),
        ("crypto",    "Crypto!"),
    ]

    for a, b in pairs:
        ha = hashlib.sha256(a.encode()).hexdigest()
        hb = hashlib.sha256(b.encode()).hexdigest()

        # count differing hex chars (each = 4 bits)
        diff_chars = sum(1 for x, y in zip(ha, hb) if x != y)
        diff_bits  = diff_chars * 4
        diff_pct   = diff_chars / len(ha) * 100

        print(f"  Input A : '{a}' → {ha[:32]}...")
        print(f"  Input B : '{b}' → {hb[:32]}...")
        print(f"  Changed : ~{diff_bits} bits ({diff_pct:.0f}% of hash) — just {len(b)-len(a)+1} char difference")
        print()

    print("  This is the Avalanche Effect — tiny input changes cause")
    print("  ~50% of the output bits to flip. Essential for security.")


# ─────────────────────────────────────────────────────────────
# 4. bcrypt Password Hashing
# ─────────────────────────────────────────────────────────────
def demo_bcrypt():
    if not BCRYPT_AVAILABLE:
        print(f"\n{SEP}")
        print("  DEMO 4: bcrypt (SKIPPED — library not installed)")
        print(f"  Run: pip install bcrypt")
        print(SEP)
        return

    print(f"\n{SEP}")
    print("  DEMO 4: bcrypt — Secure Password Hashing")
    print(SEP)

    password = "MyS3cur3P@ssword!"
    print(f"\n  Password : '{password}'")

    # Hash with cost factor 12
    start = time.perf_counter()
    salt   = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password.encode(), salt)
    elapsed = (time.perf_counter() - start) * 1000

    print(f"  bcrypt hash : {hashed.decode()}")
    print(f"  Time taken  : {elapsed:.0f} ms (intentionally slow!)")

    # Decode hash components
    parts = hashed.decode().split("$")
    print(f"\n  Hash breakdown:")
    print(f"    $2b$  → bcrypt version")
    print(f"    ${parts[2]}$  → cost factor (2^12 = {2**12:,} iterations)")
    print(f"    {parts[3][:22]}  → salt (22 chars, auto-generated)")
    print(f"    {parts[3][22:]}  → hash (31 chars)")

    # Verify
    print(f"\n  Verification:")
    correct = bcrypt.checkpw(password.encode(), hashed)
    wrong   = bcrypt.checkpw(b"wrongpassword", hashed)
    print(f"    Correct password → {'✅ MATCH' if correct else '❌ FAIL'}")
    print(f"    Wrong   password → {'❌ Should not match!' if wrong else '✅ Correctly REJECTED'}")

    # Same password → different hashes (salt uniqueness)
    h2 = bcrypt.hashpw(password.encode(), bcrypt.gensalt(rounds=12))
    h3 = bcrypt.hashpw(password.encode(), bcrypt.gensalt(rounds=12))
    print(f"\n  Salt uniqueness (same password, 3 different hashes):")
    print(f"    {hashed.decode()}")
    print(f"    {h2.decode()}")
    print(f"    {h3.decode()}")
    print(f"  All different: {hashed != h2 != h3} ✅  (defeats rainbow tables)")
    print(f"  All verify OK: {all(bcrypt.checkpw(password.encode(), h) for h in [hashed,h2,h3])} ✅")

    print(f"\n  Why slow is good for passwords:")
    print(f"    bcrypt took ~{elapsed:.0f}ms. An attacker trying 1 billion passwords")
    print(f"    would need {elapsed/1000 * 1_000_000_000 / 3600 / 24 / 365:.0f} years at this speed.")


# ─────────────────────────────────────────────────────────────
# 5. HMAC — Keyed Hash for Message Authentication
# ─────────────────────────────────────────────────────────────
def demo_hmac():
    print(f"\n{SEP}")
    print("  DEMO 5: HMAC — Message Authentication Code")
    print(SEP)
    print("  HMAC combines a secret key with a hash function.")
    print("  Verifies BOTH integrity AND authenticity of a message.\n")

    secret_key = b"my-super-secret-api-key-2025"
    messages   = [
        b"Transfer $100 to account 12345",
        b"Transfer $100 to account 99999",   # tampered amount target
        b"Transfer $100 to account 12345",   # same as first → same HMAC
    ]

    for i, msg in enumerate(messages, 1):
        mac = hmac.new(secret_key, msg, hashlib.sha256).hexdigest()
        print(f"  Message {i} : {msg.decode()}")
        print(f"  HMAC-SHA256: {mac}")
        print()

    print("  Observation:")
    print("  ✅ Message 1 & 3 are identical → same HMAC (integrity verified)")
    print("  ❌ Message 2 (tampered) → completely different HMAC (tampering detected)")
    print("\n  HMAC Use Cases:")
    print("  - API authentication (JWT signatures)")
    print("  - TLS message authentication (prevents MITM tampering)")
    print("  - Webhook verification (GitHub, Stripe, etc.)")

    # Demonstrate tamper detection
    original_msg = b"User: admin, Action: view"
    tampered_msg = b"User: admin, Action: delete"
    mac_orig     = hmac.new(secret_key, original_msg, hashlib.sha256).digest()
    is_valid_orig    = hmac.compare_digest(mac_orig,
                        hmac.new(secret_key, original_msg, hashlib.sha256).digest())
    is_valid_tamper  = hmac.compare_digest(mac_orig,
                        hmac.new(secret_key, tampered_msg, hashlib.sha256).digest())
    print(f"\n  Tamper detection demo:")
    print(f"  Original message verified : {'✅ Valid' if is_valid_orig else '❌ Invalid'}")
    print(f"  Tampered message verified : {'✅ Valid' if is_valid_tamper else '❌ Rejected — tampering detected!'}")


# ─────────────────────────────────────────────────────────────
# 6. Practical: File Integrity Checker
# ─────────────────────────────────────────────────────────────
def demo_file_integrity():
    print(f"\n{SEP}")
    print("  DEMO 6: Practical File Integrity Checker")
    print(SEP)
    print("  SHA-256 is used to verify files haven't been tampered with.\n")

    # Create a temp test file
    test_file = "/tmp/test_integrity.txt"
    with open(test_file, "w") as f:
        f.write("This is a sample file for integrity checking.\n")
        f.write("Cybersecurity Internship – Week 2 Task 4\n")
        f.write("Author: Harshit\n")

    def sha256_file(path):
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
        return h.hexdigest()

    original_hash = sha256_file(test_file)
    print(f"  File         : {test_file}")
    print(f"  Original SHA-256: {original_hash}")
    print(f"\n  [Simulating file download / transfer...]\n")

    # Verify unmodified
    verify_hash = sha256_file(test_file)
    match = verify_hash == original_hash
    print(f"  Verification (unmodified): {'✅ PASS — file is intact' if match else '❌ FAIL'}")

    # Simulate tampering
    with open(test_file, "a") as f:
        f.write("** MALICIOUS CONTENT INJECTED **\n")

    tampered_hash = sha256_file(test_file)
    tamper_match  = tampered_hash == original_hash
    print(f"  Verification (tampered)  : {'✅ PASS' if tamper_match else '❌ FAIL — file has been modified!'}")
    print(f"\n  Original hash : {original_hash}")
    print(f"  Tampered hash : {tampered_hash}")
    print(f"\n  Real-world use: Linux ISOs, software downloads, git commits,")
    print(f"  digital forensics — SHA-256 checksums are published by vendors")
    print(f"  so users can verify downloads weren't tampered with.")

    os.remove(test_file)


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\n{'#'*62}")
    print("  HASHING ALGORITHMS — CODE EXAMPLES")
    print("  Week 2 – Task 4  |  Cybersecurity Internship")
    print("  Author: Harshit  |  June 2025")
    print(f"{'#'*62}")

    demo_sha()
    demo_md5_vs_sha256()
    demo_avalanche()
    demo_bcrypt()
    demo_hmac()
    demo_file_integrity()

    print(f"\n{SEP}")
    print("  ALL DEMOS COMPLETE")
    print(f"{SEP}\n")
