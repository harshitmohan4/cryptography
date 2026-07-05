# 🔐 Introduction to Cryptography – Week 2 Task 4

## Overview

This repository covers the fundamentals of cryptography — symmetric and asymmetric encryption, hashing algorithms, and their real-world applications. Created as part of **Week 2 – Task 4** of the Cybersecurity Internship program.

## Learning Objectives

- Understand symmetric vs asymmetric encryption
- Learn how hashing algorithms work and when to use each
- Explore real-world applications (TLS, passwords, digital signatures)
- Write practical Python code demonstrating hashing

---

## 📁 Repository Structure

```
cryptography/
├── README.md
├── requirements.txt
├── presentation/
│   └── cryptography_presentation.pptx   # 9-slide deck
├── code/
│   ├── hashing_examples.py              # 6 Python demos
│   └── demo_output.txt                  # Terminal output evidence
└── docs/
    └── cryptography_summary.md          # Quick reference notes
```

---

## 🚀 Run the Code

```bash
pip install -r requirements.txt
python code/hashing_examples.py
```

**What it demonstrates:**
1. SHA-256 and SHA-512 hashing
2. MD5 vs SHA-256 — why MD5 is broken
3. Avalanche effect — tiny change → huge hash difference
4. bcrypt password hashing + verification
5. HMAC — keyed message authentication
6. File integrity checker (real-world use case)

---

## 📊 Presentation Topics (9 Slides)

1. Title slide
2. What is Cryptography? (CIA Triad + terminology)
3. Symmetric Encryption (AES, ChaCha20, flow diagram)
4. Asymmetric Encryption (RSA, ECC, key pairs)
5. Symmetric vs Asymmetric — comparison table
6. Hashing Algorithms — properties and one-way function
7. Hashing Algorithms — comparison table (MD5 → Argon2)
8. Real-World Applications (TLS, passwords, blockchain)
9. Key Takeaways

---

## 👤 Author

**Harshit**
MCA – Cybersecurity Specialization | Jain University, Bangalore
Cybersecurity Internship – Week 2, Task 4
