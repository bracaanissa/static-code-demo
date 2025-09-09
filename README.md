\# Static Code Analysis Demo



This project demonstrates identifying and fixing insecure code patterns using Bandit.



\## What’s here

\- vulnerable\_app.py → initially contained a security vulnerability

\- requirements.txt → Bandit installed

\- Virtual environment and .gitignore for cleanliness



\## How it works

1\. Bandit scans the code for security issues.

2\. Initially, it detects the use of `eval()` (unsafe).

3\. Code is then fixed to remove the vulnerability.

4\. Bandit run again → no issues detected.



\## Why it matters

Shows secure coding practices, learning from tools, and ability to fix vulnerabilities.



