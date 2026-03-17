from time import time

request_log = {}

def check_rate_limit(ip: str):
    current_time = time()

    # create entry if not exists
    if ip not in request_log:
        request_log[ip] = []

    # keep only last 60 seconds
    request_log[ip] = [
        t for t in request_log[ip] if current_time - t < 60
    ]

    # limit = 5 requests per minute
    if len(request_log[ip]) >= 5:
        return False

    request_log[ip].append(current_time)
    return True