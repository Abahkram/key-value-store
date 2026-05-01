# In-Memory Key-Value Store

A simple in-memory key-value store built in Python, inspired by Redis.

## Features

- O(1) key-value storage using dictionary
- SET, GET, DELETE commands
- TTL (time-to-live) support
- Command-line interface

## Usage

Run:

```bash
python main.py
Commands

SET key value [ttl]
GET key
DELETE key
EXIT

Example
SET name Mark
GET name
→ Mark

SET temp data 3
GET temp
→ data

(wait 4 seconds)

GET temp
→ None
Tech
Python
Data structures (dict)
Time-based expiration
