"""
Call analytics demo (dummy data only).

Shows two things:
  1. Call recordings for one customer.
  2. Inbound vs outbound call volume per day, month and year.

The data is randomly generated and shaped like Twilio's Calls and Recordings
resources. In a real setup, MockTwilioClient would be replaced by the official
Twilio client, with credentials read from environment variables:

    from twilio.rest import Client
    client = Client(os.environ["TWILIO_ACCOUNT_SID"], os.environ["TWILIO_AUTH_TOKEN"])
    calls = client.calls.list(start_time_after=start, start_time_before=end)
    recordings = client.recordings.list(call_sid=call.sid)

Recordings contain real voices and personal data. Never publish real ones.
"""
import random
import uuid
from collections import defaultdict
from datetime import datetime, timedelta, timezone

random.seed(7)
CUSTOMERS = ["Customer A", "Customer B", "Customer C", "Customer D", "Customer E"]
DIRECTIONS = ["inbound", "outbound-api", "outbound-dial"]


def fake_sid(prefix):
    return prefix + uuid.UUID(int=random.getrandbits(128)).hex


class MockTwilioClient:
    """Generates dummy calls shaped like Twilio's Calls resource."""

    def __init__(self, days=1000):
        end = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
        self.calls = []
        for customer in CUSTOMERS:
            base = random.randint(15, 45)
            for d in range(days):
                day = end - timedelta(days=d)
                factor = 0.25 if day.weekday() >= 5 else 1
                for _ in range(int(base * factor * random.uniform(0.7, 1.3))):
                    recorded = random.random() < 0.6
                    self.calls.append({
                        "sid": fake_sid("CA"),
                        "customer": customer,
                        "direction": random.choices(DIRECTIONS, [5, 2, 3])[0],
                        "start_time": day + timedelta(seconds=random.randint(28800, 64800)),
                        "duration": random.randint(20, 900),
                        "status": "completed",
                        "recording": {"sid": fake_sid("RE")} if recorded else None,
                    })

    def calls_for(self, customer):
        return [c for c in self.calls if c["customer"] == customer]


def recordings_for_customer(client, customer):
    recs = [c for c in client.calls_for(customer) if c["recording"]]
    return sorted(recs, key=lambda c: c["start_time"], reverse=True)


def volume_by_period(calls, granularity):
    fmt = {"day": "%Y-%m-%d", "month": "%Y-%m", "year": "%Y"}[granularity]
    out = defaultdict(lambda: {"inbound": 0, "outbound": 0})
    for c in calls:
        key = c["start_time"].strftime(fmt)
        out[key]["inbound" if c["direction"] == "inbound" else "outbound"] += 1
    return dict(sorted(out.items()))


if __name__ == "__main__":
    client = MockTwilioClient()
    customer = "Customer A"

    recs = recordings_for_customer(client, customer)
    minutes = sum(c["duration"] for c in recs) / 60
    print(f"{customer}: {len(recs)} recorded calls, {minutes:.0f} minutes in total\n")
    print("Latest 5 recordings:")
    for c in recs[:5]:
        print(f"  {c['recording']['sid']}  {c['start_time']:%Y-%m-%d %H:%M}  "
              f"{c['direction']:<13} {c['duration']}s")

    calls = client.calls_for(customer)
    for gran, tail in (("day", 7), ("month", 12), ("year", 5)):
        print(f"\nVolume per {gran} (inbound / outbound):")
        for period, v in list(volume_by_period(calls, gran).items())[-tail:]:
            print(f"  {period}: {v['inbound']} / {v['outbound']}")
