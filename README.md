# Theatre booking in Java

A console exercise in modelling state. Row one has 12 seats and row two has 16. The original program failed on a non-existent third row. A shared input reader now validates each coordinate before accessing the seat array.

The regression harness drives the actual application in a temporary directory. It tries malformed input, both last seats, a duplicate reservation, a show, a user and two separate exports. Snapshots are plain text. Use fictional names only.

## Check a booking by hand

Run the [sample session](demo.in). The first attempt to buy seat 12 in row 1 succeeds. The second should leave the map unchanged. Row 1 ends in `[X]` after eleven open seats and all sixteen seats in row 2 remain open. Restarting the program clears both rows.

## Run locally

Install a JDK (17 or later) and Python 3.11+ for the test driver. Quit with 0.

```bash
java App.java
python3 test_app.py
```

## Provenance and scope

Reconstruction of a first-year booking exercise. It maintains one seating plan in memory. The shows and users are independent lists. There is no payment handling or concurrent booking.

## Replay a booking

Run `java App.java < demo.in` in a shell with input redirection. The [example](demo.in) adds a matinee and a fictional guest, books seat 12 in row 1 and tries to book it again. The final map should contain exactly one occupied seat.

| Command | Effect |
| --- | --- |
| 1 | Validate row and seat before changing availability |
| 2 | Display the current seating plan |
| 3 or 4 | Append a non-blank show or user name |
| 5 | Export a new snapshot in the working directory |
| 0 | End the session and discard in-memory state |

The integration test replays the example and interrupts a separate booking between row and seat selection. An incomplete request must leave the session without a purchase. Exported names are plain text. The application cannot reload a snapshot.
