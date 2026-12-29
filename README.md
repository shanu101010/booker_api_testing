# Hotel Booking API Testing with Python and pytest

API testing of [Restful-Booker](https://restful-booker.herokuapp.com), a practice booking service.

**Tools:** Python, pytest, requests

## Results
5 tests: **2 passed, 3 failed**. The failures are input validation defects.

| Test case | Expected | Result |
|---|---|---|
| Create a booking and read it back | Saved data matches | Pass |
| Change and cancel a booking | Change saved, booking removed | Pass |
| Empty first name | Rejected | Fail |
| Negative price | Rejected | Fail |
| Check-out before check-in | Rejected | Fail |

## Defects found
| # | Defect | Severity |
|---|---|---|
| 1 | Booking accepted with an empty first name | Medium |
| 2 | Booking accepted with a negative price | High |
| 3 | Booking accepted with check-out before check-in | High |

Expected rejection rules are my assumptions about how a booking system should behave.

## How to run
```
pip install pytest requests
pytest test_booker.py -v
```
