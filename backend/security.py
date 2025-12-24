import time

REQUESTS = {}
MAX = 5

def rate_limit(ip):
    now = time.time()
    REQUESTS.setdefault(ip, [])
    REQUESTS[ip] = [t for t in REQUESTS[ip] if now - t < 60]

    if len(REQUESTS[ip]) >= MAX:
        raise Exception("Rate limit exceeded")

    REQUESTS[ip].append(now)
