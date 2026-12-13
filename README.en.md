# Nalog IP

**How much tax was assessed, and how much still needs to be transferred?**

Codex · [v1.0.0](https://github.com/NGerasimoB/nalog-ip/releases/tag/v1.0.0) · [Русский](README.md)

[Features](#features) · [Install](#install) · [Commands](#commands) · [FAQ](#faq)

<a name="features"></a>

## What Nalog IP does

Helps Russian sole proprietors using the simplified tax system (USN) reconcile bank statements, sales reports and the unified tax account (ENS). It distinguishes confirmed amounts from estimates.

```text
$nalog-ip Walk me through the sample quarter in examples/quarter.md.
Show the advance payment calculation and how much to add to the ENS.
```

## Why use it

In the [worked example](nalog-ip/examples/quarter.md), the advance payment is **RUB 10,200**. It has not yet been applied against the balance and no other debits are due before the deadline.

| Available ENS balance | Transfer needed | Remaining balance |
|---:|---:|---:|
| RUB 3,000 | **RUB 7,200** | RUB 0 |
| RUB 12,000 | **RUB 0** | RUB 1,800 |

The tax amount stays the same. The transfer changes because some or all of it is already funded.

## Features

| Task | Result |
| :--- | :--- |
| Bank and ENS | Separate assessment, receipt of funds, reservations and allocation to an obligation. |
| USN and contributions | Estimate cumulative advances and annual tax using the period, region, regime, employees, contributions and prior advances. Keep closure and re-registration periods separate. |
| Card payments and marketplaces | Link customer payment, VAT, fees, refunds and net payouts across quarters. |
| Filing | Prepare drafts and distinguish submission, acceptance and posting to the account. |
| Period close | Identify missing statements and disputed entries. Request an Excel breakdown by transaction. |
| Personal property deduction | Review purchase costs, mortgage interest, previous claims and relevant income separately from business taxes. |

## How it works

1. Specify the period, region, USN tax base and whether you employ staff.
2. Supply statements and sales reports. For payment reconciliation add ENS history and tax authority records.
3. Review disputed entries. The result shows confirmed amounts, missing data and the calculation.

<a name="install"></a>

## Installation

Paste into Codex:

```text
Install only the complete nalog-ip/ folder from https://github.com/NGerasimoB/nalog-ip,
branch main, into $CODEX_HOME/skills/nalog-ip/.
Preserve local edits. Check skill discovery and Python 3 availability.
Report any missing requirements. Do not access personal accounts.
```

<details>
<summary><strong>Requirements and access</strong></summary>

Codex on Windows, macOS or Linux. The optional calculator uses Python 3 and the standard library. The skill has no built-in connection to banks or tax authorities. It uses supplied documents or an authorized read-only view. The owner handles login confirmation, signing, filing and payment. The sample transactions are fictional.

</details>

<details>
<summary><strong>Manual installation</strong></summary>

Download the [v1.0.0 package](https://github.com/NGerasimoB/nalog-ip/releases/download/v1.0.0/nalog-ip.zip) and extract it. Copy the full `nalog-ip` folder to `$CODEX_HOME/skills/`, usually `~/.codex/skills/` or `%USERPROFILE%\.codex\skills\` on Windows. For project-only use, choose the project’s `.agents/skills/` folder.

```text
skills/nalog-ip/SKILL.md
skills/nalog-ip/examples/
skills/nalog-ip/references/
skills/nalog-ip/scripts/
```

</details>

<details>
<summary><strong>Verification, updates and removal</strong></summary>

In a new chat select `$nalog-ip` and try the opening prompt. Expect RUB 10,200 before reductions in the example. Save local edits and replace only the skill folder to update. To uninstall, remove that folder.

</details>

<a name="commands"></a>

## Commands

| Request | Result |
| :--- | :--- |
| `$nalog-ip Separate revenue from personal transfers and match refunds to sales` | Classified and unresolved entries |
| `$nalog-ip Reconcile a March 31 sale with an April 2 payout using the contract and agent report` | Recognition date, gross sale and payout |
| `$nalog-ip Compare the notice, receipt and ENS history` | Assessments, allocations and required top-up |

<a name="faq"></a>

## FAQ

<details>
<summary><strong>Can I try it without personal records?</strong></summary>

Yes. The `examples` folder includes a fictional statement and a worked CSV.

</details>

<details>
<summary><strong>Can I run the calculator directly on a bank statement?</strong></summary>

No. The script expects a prepared CSV register. Review the original statement in chat first.

</details>

<details>
<summary><strong>Change history</strong></summary>

v1.0.0 · Initial release with bank and ENS reconciliation, a local calculator and a sample quarter.

</details>

<details>
<summary><strong>Technical documentation and local calculator</strong></summary>

From the skill folder, run this example for USN income with one verified rate:

```shell
python scripts/usn_register.py examples/register.csv --end 2026-03-31 --rate 6 --complete
```

Sample sales excluding VAT: RUB 180,000. Refunds excluding VAT: RUB 10,000. Net income: RUB 170,000. Tax before reductions and previous advances: RUB 10,200.

Use `--complete` only after confirming coverage from the beginning of the tax period. Duplicate IDs, unresolved entries and dates outside the period prevent a final total. The script does not determine eligibility for benefits or retrieve an ENS balance.

[Register format](nalog-ip/references/period-close.md) · [Bank and ENS](nalog-ip/references/reconciliation.md) · [Tax and filing](nalog-ip/references/tax-and-reporting.md) · [Marketplaces](nalog-ip/references/marketplace.md) · [Property deduction](nalog-ip/references/property-deduction.md) · [Sample CSV](nalog-ip/examples/register.csv)

</details>

<details>
<summary><strong>License</strong></summary>

No repository-wide license is specified.

</details>

---

Author: [NGerasimoB](https://github.com/NGerasimoB) · [Skill catalog](https://github.com/NGerasimoB)
