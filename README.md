# Theatre booking in Java

A console exercise in modelling state. Row one has 12 seats and row two has 16. The original program failed on a non-existent third row. A shared input reader now validates each coordinate before accessing the seat array.

The regression harness drives the actual application in a temporary directory. It tries malformed input, both last seats, a duplicate reservation, a show, a user and two separate exports. Snapshots are plain text. Use fictional names only.

## Run locally

Install a JDK (17 or later) and Python 3.11+ for the test driver. Quit with 0.

```bash
java App.java
python3 test_app.py
```

## Provenance and scope

AI-assisted reconstruction of a first-year booking exercise. It maintains one seating plan in memory. The shows and users are independent lists. There is no payment handling or concurrent booking.
