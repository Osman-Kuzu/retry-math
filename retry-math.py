import sys

def main():
    if len(sys.argv) != 4:
        print("usage: python retry-math.py <attempts> <base-seconds> <cap-seconds>", file=sys.stderr)
        return 2
    attempts, base, cap = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    if attempts < 1:
        print("attempts must be >= 1", file=sys.stderr)
        return 2
    waits = []
    for i in range(1, attempts):
        waits.append(min(cap, base * (2 ** (i - 1))))
    longest = max(waits) if waits else 0
    total = sum(waits)
    shown = ",".join(str(int(w)) if w == int(w) else str(w) for w in waits) or "-"
    print(f"tries: {attempts}")
    print(f"waits: {shown}")
    print(f"longest: {int(longest) if longest == int(longest) else longest}")
    print(f"total: {int(total) if total == int(total) else total}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
