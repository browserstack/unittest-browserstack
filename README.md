# unittest with BrowserStack

Sample repository to run Python `unittest` + Selenium tests on BrowserStack Automate using the [BrowserStack Python SDK](https://www.browserstack.com/docs/automate/selenium/sdk).

> The legacy capability-based sample (`manager.py`) is still present in this repo. The files below are the recommended, SDK-based way to run on BrowserStack.

## Prerequisites

- Python 3.8 or higher (3.9.13 recommended).
- A BrowserStack account — grab your username and access key from the [Automate dashboard](https://www.browserstack.com/accounts/automate).

## Setup

Clone this repository:

```bash
git clone https://github.com/browserstack/unittest-browserstack.git
cd unittest-browserstack
```

Install the dependencies (this includes the BrowserStack SDK):

```bash
pip install -r requirements.txt
```

Set your BrowserStack credentials as environment variables:

```bash
export BROWSERSTACK_USERNAME=<your-browserstack-username>
export BROWSERSTACK_ACCESS_KEY=<your-browserstack-access-key>
```

Alternatively, edit `browserstack.yml` and replace `YOUR_USERNAME` / `YOUR_ACCESS_KEY` with your credentials.

## Run Sample Test

```bash
browserstack-sdk python -m unittest tests/bstack_sample_test.py
```

## Run Local Test

```bash
browserstack-sdk python -m unittest tests/bstack_local_test.py
```

## Notes

- View your test runs, sessions, video recordings and logs on the [BrowserStack Automate dashboard](https://automate.browserstack.com/).
- Platforms, parallelism, BrowserStack Local and observability are all configured in `browserstack.yml` — no changes to your test code are required.
- The `local` test runs against `http://bs-local.com:45454` through the BrowserStack Local tunnel (`browserstackLocal: true` in `browserstack.yml`).
