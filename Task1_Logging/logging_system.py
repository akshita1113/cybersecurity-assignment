import hashlib

def generate_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()

logs = []
prev_hash = "0"

for i in range(3):
    data = f"Log entry {i}"
    combined = data + prev_hash
    current_hash = generate_hash(combined)
    logs.append((data, current_hash))
    prev_hash = current_hash

def verify_logs(logs):
    prev_hash = "0"
    for data, stored_hash in logs:
        new_hash = generate_hash(data + prev_hash)
        if new_hash != stored_hash:
            return "Tampering detected"
        prev_hash = stored_hash
    return "Logs are secure"

print(verify_logs(logs))

logs[1] = ("Hacked Log", logs[1][1])

print(verify_logs(logs))
