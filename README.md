# Data Pace

Plan a shared internet bundle before it runs out. Enter the bundle size in GB, GB used through yesterday, start date, today's date and renewal date.

    python3 app.py 30 10 2026-01-01 2026-01-05 2026-01-11

This example leaves 20 GB for six days. A daily target of 3.33 GB stays within the cap. The four completed days suggest 25 GB of total use at the current pace.

The daily target rounds down to 0.01 GB. Renewal begins a new cycle. The forecast assumes steady usage and excludes rollover, bonus bundles and separate peak rates. No provider login is required.

## Setup and tests

Use Python 3.10 or later with the standard library. Run these commands from this project folder.

    python3 app.py --help
    python3 -m unittest -v
