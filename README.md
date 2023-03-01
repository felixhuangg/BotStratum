# AuroraSignal

AuroraSignal is a solo toolkit that captures evening market noise, synthesizes it as thematic signals, and exposes a CLI for light-weight review before any "real" bot takes over. The idea is to mimic an analog of a personal bot project that the developer would quietly iterate on at night, logging observations and pretending to act on them later.

## Features

- Generates mock sentiment entries with contextual tags and jittered timing just like a scattershot trading watchlist.
- Logs the generated signals to rotating files so there's a trace of “ongoing work.”
- Provides a no-frills CLI to preview the current batch of mock signals or dump them as JSON.
- Keeps every enhancement in small, incremental commits as the project naturally evolves.

## Getting Started

1. Clone the repository and make sure Python 3.10+ is available.
2. Install dependencies via `pip install -r requirements.txt` (this project is intentionally light; reference `requirements-dev.txt` for extras).
3. Run `aurora update` to append another random signal, or `aurora preview` to read the last batch.

## Development Notes

- Treat every new idea as a night after-work experiment; commit incrementally with clear notes on what changed.
- Keep the command-line interface simple so the focus stays on signal quality instead of exotic automation.
