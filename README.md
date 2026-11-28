# Call Analytics Demo

A sanitised demo of two telephony reports:

1. **Call recordings for one customer**: list, count, total and average length, filter by direction.
2. **Inbound vs outbound call volume** per day, month and year, for one customer or all.

**Live demo:** https://sergiosoares1983.github.io/twilio-call-analytics-demo/

> **All data is randomly generated.** There are no real customers, phone numbers, calls or recordings, and no audio. Phone numbers use the UK range reserved for drama and examples.

## Why this matters

Support and operations teams often need to answer questions like "how many calls did this customer have last month?" or "can I find the recordings for this customer?". Doing that by hand in a dashboard is slow. This demo shows the same reports built from API data.

## How it maps to a real telephony API

The dummy records use the same fields as Twilio's Calls and Recordings resources: call ID, direction (`inbound`, `outbound-api`, `outbound-dial`), start time, duration and status.

In a real setup the mock client is replaced with the official client:

```python
from twilio.rest import Client
import os

client = Client(os.environ["TWILIO_ACCOUNT_SID"], os.environ["TWILIO_AUTH_TOKEN"])
calls = client.calls.list(start_time_after=start, start_time_before=end)
recordings = client.recordings.list(call_sid=call.sid)
```

Credentials come from environment variables and are never stored in the code.

## What's in this repo

| File | What it does |
|---|---|
| `index.html` | Interactive dashboard. Pick a customer, filter recordings, switch between day, month and year. |
| `call_analytics_demo.py` | Python version of the same logic. Prints recordings and volume tables in the terminal. |

## Run the Python script

Requires Python 3.8 or newer. No extra packages.

```bash
python call_analytics_demo.py
```

## Notes on real data

- Call recordings contain real voices and personal data. Real recordings should never be put in a public repo or demo.
- Recording calls needs a lawful basis and consent under rules such as UK GDPR. Access to recordings should be limited and logged.
- Customer is a label here. In a real account it could be a subaccount or a set of phone numbers.

## Author

Sergio Soares: IT Support / Technical Support Engineer
[LinkedIn](https://linkedin.com/in/sergio-soares-513b42140)
