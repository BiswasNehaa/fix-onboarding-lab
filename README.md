# FIX Client Onboarding Lab

A small Python project for learning how a trading client connects to a broker using FIX 4.4 (Financial Information eXchange). The goal is to practice the basics of FIX onboarding: setting up a connection, checking order responses, and troubleshooting with message logs. The broker and orders will run locally and use simulated trades.

**Status: In progress.** The first script reads a sample order from a human-readable FIX excerpt. The client and simulated broker are still to come.

## Run the first example

With Python 3.9 or newer, run this from the repository folder:

```powershell
python read_fix.py
```

Expected output:

```text
Order ID: ORD-001
Symbol: AAPL
Quantity: 10
Order type: Limit
Limit price: 190.00
Execution report matches order: True
Shares filled so far: 3
Shares still waiting: 7
```

The script reads fields in `tag=value` form. For example, `11=ORD-001` gives the client's order ID, which can also appear in the broker's reply so the client knows which order the reply belongs to. The sample uses `|` between fields for readability; messages sent over a FIX connection use a nonprinting separator called SOH.

## Planned demo

- Connect a local client to a simulated broker and complete a FIX Logon.
- Send a limit order and verify the acknowledgment and simulated fill.
- Send a test order that the broker rejects, then find the reason in the message log.
- Record the expected and actual results for each scenario.
