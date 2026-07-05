# Cryptography – Quick Reference Summary

**Author:** Harshit | Week 2 – Task 4 | Cybersecurity Internship

## Symmetric Encryption
| Algorithm | Key Size | Status | Use Case |
|-----------|----------|--------|----------|
| AES-256 | 256-bit | ✅ Gold standard | TLS, file encryption |
| ChaCha20 | 256-bit | ✅ Modern | TLS 1.3, mobile |
| 3DES | 168-bit effective | ⚠️ Legacy | Being phased out |
| DES | 56-bit | ❌ Broken | Never use |

**One shared key. Fast. Key distribution is the challenge.**

## Asymmetric Encryption
| Algorithm | Status | Use Case |
|-----------|--------|----------|
| RSA-2048 | ✅ Secure | TLS handshake, email encryption |
| ECC | ✅ Modern | TLS 1.3, blockchain wallets |
| Diffie-Hellman | ✅ Secure | Key exchange protocol |

**Public key encrypts. Private key decrypts. Slow but solves key distribution.**

## Hashing
| Algorithm | Output | Status | Use Case |
|-----------|--------|--------|----------|
| MD5 | 128-bit | ❌ Broken | Never |
| SHA-256 | 256-bit | ✅ Secure | TLS, git, integrity |
| bcrypt | 60 chars | ✅ Secure | Passwords |
| Argon2 | Variable | ✅ Best | Modern passwords |

**One-way. Not reversible. bcrypt/Argon2 for passwords (slow = secure).**

## TLS Uses All Three
```
Asymmetric (ECC) → key exchange
Symmetric (AES-256) → data encryption  
Hashing (SHA-256) → message integrity
```
