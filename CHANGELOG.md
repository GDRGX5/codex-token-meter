# Changelog

## 1.6.0 - 2026-12-15

- Added GPT-6.3 Astra Standard pricing, including cached input, 30-minute cache writes and long-context rates above 272,000 input tokens.
- Fixed missing usage when Codex JSONL events include whitespace around field separators.
- Added regression tests for pricing boundaries, model matching, CLI reports and dashboard data.

## 1.5.0 - 2026-11-22

- Added standard USD estimates for GPT-6.2 Astra, GPT-6.2 Sol, and GPT-6.1 Terra, including long-context pricing.

## 1.4.0 - 2026-10-11

- Added standard text-token pricing for GPT-6.1 Sol, GPT-6 Sol, and GPT-6 Luna.
- Kept Sol generations separate to account for their different cached-input rates.
- Included cache writes and the 272K long-context pricing boundary for all three models.

## 1.3.0 - 2026-09-06

- Added GPT-6 Astra token pricing, including cached input, cache writes, and long-context multipliers.
- Silenced harmless localhost dashboard tracebacks when a browser cancels a response.

## 1.2.0 - 2026-08-31

- Standardized all cost displays and report metadata on US dollars (USD).
- Removed the exchange-rate conversion option from the CLI, web dashboard, and documentation.
- Rewrote the English README in a shorter, more practical author voice.

## 1.1.1 - 2026-08-31

- Rebuilt the release archive with Windows Explorer-compatible ZIP paths.

## 1.1.0 - 2026-08-31

- Added English and Traditional Chinese CLI output.
- Added a bilingual localhost web dashboard.
- Added immediate scan progress in the terminal.
- Added portable Windows, macOS, and Linux launchers.
- Added GitHub-ready documentation, tests, MIT license, and security guidance.

## 1.0.0 - 2026-08-30

- Initial local Codex token usage and API-equivalent cost reporter.
