# Password Hashing Benchmark Lab

Tested on: MacBook Pro 2017 (Intel i5), Python 3.11

| Algorithm | Hashes/sec | Est. time for 26^8 (1 core) |
|---|---|---|
| MD5 | 486,006 | 5.0 days |
| SHA-256 | 683,476 | 3.5 days |
| PBKDF2-HMAC-SHA256 (600k) | 1.2 | 5,436 years |
| scrypt (N=2^14) | 17.8 | 372 years |

## Terminal Output
```text
== Speed: more hashes/sec = easier for an attacker to guess ==
MD5 (fast, unsafe)                 417,355.8 hashes/sec
SHA-256 (fast, unsafe)             584,179.0 hashes/sec
PBKDF2-HMAC-SHA256 600k                  1.2 hashes/sec
scrypt (N=2^14, r=8, p=1)               17.9 hashes/sec

== Time to try every 8-letter lowercase password (1 CPU core) ==
Search space: 208,827,064,576 candidates
MD5 (fast, unsafe)                      5.8 days
SHA-256 (fast, unsafe)                  4.1 days
PBKDF2-HMAC-SHA256 600k            5,638.7 years
scrypt (N=2^14, r=8, p=1)            370.6 years
Note: GPUs are far faster than one CPU core, so real attackers do better.

== Salt effect: same password, different stored hashes ==
MD5, no salt  : 9cc2ae8a1ba7a93da39b46fc1019c481
MD5, no salt  : 9cc2ae8a1ba7a93da39b46fc1019c481 (identical = easy to spot reuse)
PBKDF2 + salt : 0b8cb2377edba0d32a196c01fa06fa41...
PBKDF2 + salt : 91d95e3613913ea3b1c9bc54fa24d305...

Algoritma seperti MD5 atau SHA-256 itu terlalu ngebut—di laptop biasa saja bisa menebak ratusan ribu password 
per detik, apalagi kalau penyerangnya pakai GPU.
Dengan salt, password yang sama persis bakal menghasilkan kode hash yang berbeda-beda, jadi hacker nggak bisa 
pakai tabel contekan (rainbow table) buat membobol banyak akun sekaligus.
PBKDF2 sengaja dibikin berat (sekitar 0,8 detik per proses). Buat kita yang cuma login sekali rasanya tetap 
instan, tapi buat penyerang yang mencoba miliaran kombinasi, waktunya bakal makan ribuan tahun.
