# Case File 1 - The Midnight Airplane Tickets: always store UTC
from datetime import datetime, timedelta, timezone

summer = timezone(timedelta(hours=-4))  # before the clock goes back
winter = timezone(timedelta(hours=-5))  # after the clock goes back

first_scan  = datetime(2026, 11, 1, 1, 15, tzinfo=summer)
second_scan = datetime(2026, 11, 1, 1, 15, tzinfo=winter)

print("Wall clock says", first_scan.strftime("%H:%M"), "and",
      second_scan.strftime("%H:%M"), "- the SAME time?!")
print("In UTC, the scans were:")
utc = timezone.utc
print("  first :", first_scan.astimezone(utc).strftime("%H:%M UTC"))
print("  second:", second_scan.astimezone(utc).strftime("%H:%M UTC"))
print("One whole hour apart. UTC never gets confused.")


# ---------------------------------------------------------------
# TRY THIS:
#   - Change the second scan to 1:45. What is the gap in minutes?
#   - Print both scans in UTC plus 5 hours 30 minutes.
