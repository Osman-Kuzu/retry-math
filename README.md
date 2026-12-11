# retry-math

Three retries is not three tries of the same length. retry-math prints the waits, the longest one, and the total.

```
python retry-math.py 5 60 90
```

```
tries: 5
waits: 60,90,90,90
longest: 90
total: 330
```

Wait n is min(cap, base * 2^(n-1)) seconds, and the first try does not wait. Exit code is 0. It does not sleep.

```
python test_retry-math.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): Jitter, and a starting wait of zero that you pass in.
