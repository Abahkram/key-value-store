from app.store import KeyValueStore

store = KeyValueStore()

print("Simple Key-Value Store. Type commands:")
print("SET key value [ttl]")
print("GET key")
print("DELETE key")
print("EXIT")

while True:
    command = input(">> ").strip().split()

    if not command:
        continue

    action = command[0].upper()

    if action == "SET":
        key = command[1]
        value = command[2]
        ttl = int(command[3]) if len(command) > 3 else None

        store.set(key, value, ttl)
        print("OK")

    elif action == "GET":
        key = command[1]
        print(store.get(key))

    elif action == "DELETE":
        key = command[1]
        store.delete(key)
        print(store.delete(key))

    elif action == "EXIT":
        break

    else:
        print("Unknown command")
