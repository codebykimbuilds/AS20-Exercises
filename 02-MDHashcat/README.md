# Exercise 2 - MD5 Hashcat

## Hashcat Benchmark

The MD5 benchmark was performed in a Kali Linux
virtual machine using Hashcat v7.1.2.

- CPU: Intel Core i7-10850H
- Backend: OpenCL (PoCL)
- Hash mode: 0 (MD5)
- Benchmark speed: 453.2 MH/s

The result demonstrates why fast hash functions
such as MD5 are unsuitable for password storage.

![Hashcat Benchmark](screenshots/benchmark.png)
