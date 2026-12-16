# Introduction

Malaysia Landlord Advisor helps residential landlords calculate rental costs, draft tenancy documents and handle disputes in Malaysia, primarily in Peninsular Malaysia.

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-2563EB)](malaysia-landlord/SKILL.md)
[![Coverage: Peninsular Malaysia](https://img.shields.io/badge/Coverage-Peninsular%20Malaysia-047857)](#problem-statement)
[![License: MIT](https://img.shields.io/badge/License-MIT-7C3AED)](#license-and-public-domain-materials)

## Installation

Copy the entire [`malaysia-landlord/`](malaysia-landlord/) folder, including its references, scripts and templates. For uploads, ZIP the folder with [`SKILL.md`](malaysia-landlord/SKILL.md) directly inside it.

| Platform | Install | Activate |
|---|---|---|
| ChatGPT Desktop | In a workspace with Skills and uploads enabled, go to **Plugins → Skills → Add → Upload from your computer** and select the ZIP. If the desktop app lacks these controls, check ChatGPT on the web in the same workspace. Availability depends on plan, workspace and client. [OpenAI instructions](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Type `@` and select **Malaysia Landlord Advisor** from the skill picker if available. |
| ChatGPT Codex CLI | Copy to `<project>/.agents/skills/malaysia-landlord/` for one project or `~/.agents/skills/malaysia-landlord/` for your account. [Codex instructions](https://learn.chatgpt.com/docs/build-skills) | Use `/skills` or type `$malaysia-landlord` in the prompt. |
| Hermes Agent | Copy to `~/.hermes/skills/malaysia-landlord/` for the default profile. Use the active profile’s skills directory for a separate profile. [Hermes instructions](https://hermesagent.com/docs/user-guide/features/skills) | Enter `/malaysia-landlord` followed by the request. |
| Claude Desktop | Enable **Code execution and file creation** in **Settings → Capabilities** if required. In **Plugins**, select **Add → Upload plugin** and upload the ZIP. In the older interface, use **Customize → Skills → + → Create skill → Upload a skill**. Use Claude on the web if your desktop client does not expose upload. [Claude instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Enable the uploaded skill and ask Claude to use **Malaysia Landlord Advisor**. |
| Claude Code | Copy to `<project>/.claude/skills/malaysia-landlord/` for one project or `~/.claude/skills/malaysia-landlord/` for local sessions across projects. [Claude Code instructions](https://code.claude.com/docs/en/skills) | Enter `/malaysia-landlord` followed by the request. |
| OpenCode | Copy to `<project>/.opencode/skills/malaysia-landlord/`. [OpenCode instructions](https://opencode.ai/docs/skills/) | Ask OpenCode to load the `malaysia-landlord` skill and state the task. |
| OpenClaw | Copy to `<workspace>/skills/malaysia-landlord/` in the relevant agent workspace. [OpenClaw instructions](https://docs.openclaw.ai/tools/skills) | Ask the agent to use the `malaysia-landlord` skill by name. |
| Other agent clients | Use the location or upload format documented by your client if it supports [Agent Skills](https://agentskills.io/specification). | Select the skill in the client's interface or ask for it by name. |

On Windows, `~` means your user home directory. For agents running in WSL, a container or on a remote machine, use the home or workspace directory inside that environment. Script execution, web access and document export depend on the host. The local calculators use Python 3.10 or later. The included document renderer uses `python-docx` for Word and LibreOffice for PDF conversion.

## Problem statement

Before handing over the keys, a landlord needs to know what to collect, when it is due and who receives it. Rent, advance rent and deposits go in separate calculations from stamp duty and solicitor fees. The agreement should state which bills the tenant pays, what the deposits cover and how the landlord will document any deductions.

A tenant who disappears can leave the landlord with unpaid rent, repairs or a utility claim. Unauthorised subletting can leave other people in the house. Cryptocurrency mining and meter tampering can leave a large electricity bill or trigger a supplier investigation. If the keys never come back, the landlord may have to establish who still occupies the property before re-letting. A court judgment can still yield nothing if the tenant has no recoverable assets. The skill helps landlords plan for those losses through screening, written terms and documented inspections and handover. It also compares the cost of lawful recovery options.

## Objectives

1. Give landlords an itemised estimate of rent, deposits, stamp duty and solicitor fees, showing who pays each amount, when it is due and whether it is refundable.
2. Help landlords screen applicants and keep records of property condition, utility bills and handover.
3. Explain lawful responses to arrears, property misuse and disputed possession, including evidence requirements, likely costs and the possibility of recovering nothing from the tenant.

## How to use

Select `malaysia-landlord` using the command or picker in the installation table. On clients that choose skills automatically, prompts about *duti setem*, *utility deposit*, *tunggakan bil elektrik*, *TNB meter tampering*, *notis pemeriksaan berkala* or *sewa tamat tetapi kunci belum dipulangkan* can trigger it.

For estimates, provide the property state, monthly rent, term, deposit multiples or amounts and covered bills. For disputes, provide the material dates, relevant clauses, account holder, evidence of service and what you know about current occupation. Redact identity and account numbers from shared documents.

**Example prompts**

- “Use Malaysia Landlord Advisor to calculate the move-in amounts for a 12-month Kedah tenancy at RM1,200 per month, with two months’ security, half a month’s utility deposit and one month’s advance rent. Show stamp duty and solicitor fees separately.”
- "Draft a tenancy agreement in English and Bahasa Melayu for a house in Kedah. Require written permission for subletting, prohibit cryptocurrency mining, and cover inspection notices and utility bills that exceed the deposit."
- “Sediakan notis bertulis untuk pemeriksaan berkala rumah sewa saya. Gunakan tempoh notis yang ditetapkan dalam perjanjian ini.”
- “I suspect that someone altered the TNB meter. The account is in my name. What records should I preserve and what should I ask TNB to verify?”
- “The tenancy expired and the tenant has stopped responding. The keys have not been returned. What can I do about vacant possession, double rent and the TNB and SADA accounts?”
- “A solicitor quoted RM5,000 to recover possession and my expected replacement rent is RM600 a month. Compare court proceedings with a documented voluntary handover and show a scenario in which I collect nothing from the former tenant.”

## What the skill does

- Calculates monthly and advance rent, security and utility deposits, stamp duty and solicitor fees, with separate totals and payees.
- Guides tenant screening, identity and contact verification, and checks for unauthorised occupants or subletting.
- Drafts or reviews tenancy agreements, notices and handover records in English and Bahasa Melayu, with Word or PDF output where supported.
- Provides periodic inspection clauses, prior written notice templates and guidance on documenting property condition.
- Assesses utility exposure for electricity, water and sewerage, including meter tampering, account transfers and arrears exceeding the utility deposit.
- Helps document unpaid rent, property damage, suspected illegal use and missed handovers, including cases where a tenant becomes unreachable.
- Explains post-expiry options for vacant possession, holding over, possible double rent and landlord-held utility accounts, with citations and conditions.
- Compares the costs of negotiations, proceedings and enforcement, including lost rent, tenant challenges and zero recovery.

## Credits

Mohammad Hafiz bin Ismail wrote and maintains this project. The installation table links to each vendor's documentation. The [bundled references](malaysia-landlord/references/) cite the relevant issuers and publishers.

## License and public-domain materials

Copyright © 2026 Mohammad Hafiz bin Ismail. Original project materials, including the skill instructions, original templates, commentary and code, are available under the [MIT License](LICENSE). A copy of the license is included in the [installable skill folder](malaysia-landlord/LICENSE).

The MIT License applies only to original project materials. The official legal texts in the reference materials are outside its scope. Section 3 of Malaysia's *Copyright Act 1987* (Act 332) excludes official legislative and regulatory texts, judicial decisions and their official translations from the definition of literary work. Third-party headnotes, commentary, proprietary formatting, unofficial translations and templates remain subject to any applicable source terms and permissions. [Copyright Act 1987, section 3 (MyIPO)](https://www.myipo.gov.my/wp-content/uploads/2025/09/Copyright-Act-1987-Act-332.pdf)
