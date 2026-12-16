# Signing costs and cash required

Use the project's Stampduty-fee-formula.md as a worked example. The old Stamp Act file in the source project is dated 1 June 2023. Its rent exemption and rate table predate the amendment. Check the execution date and any subsequent amendments or relief orders online every time. Keep original instrument, counterparts, professional fee, service tax, disbursements and refundable funds distinct.

## Ordinary fixed monthly rent

For an ordinary new residential agreement without fine, premium, stepped rent or additional consideration, use Python 3.10+ from the skill directory. This is a worked scenario only.

    python scripts/costs.py --signed 2026-12-16 --rent 2000 --months 12 --copies 1 --kind tenancy --security-months 2 --utility 1000 --other 0 --advance 2000 --sst 8

- Supply the actual or clearly labelled proposed execution date in ISO format. Confirm the term in whole months and the number of additional counterparts to stamp. A photocopy for reference is not necessarily a chargeable instrument.
- Use --kind duty-only to omit professional fees, tenancy for a confirmed tenancy, or lease for a confirmed lease. Check title, term, consents, option wording and registration, especially over three years. Refer uncertain or long arrangements to a conveyancing solicitor. For indefinite terms, part months, mixed payments, premiums, special reliefs or pre-2025 execution, research individually and show manual workings.
- Use either --security-months, --utility-months and --advance-months as independent multiples of monthly rent, or their respective fixed RM options --security, --utility and --advance. Do not assume the tenancy length is the security period. A fixed RM amount controls even when its equivalent in months is rounded. Use --other for additional refundable deposits only. Identify each separately in the answer. Enter zero only for confirmed absence.
- Use --utility-covers electricity water iwk for a single fund covering all three. Omit individual names for excluded services. Ask which components apply using [utilities.md](utilities.md). Where separate caps apply, reconcile each pot individually without transferring unused money. Show any supplier deposit in its own row outside landlord receipts.
- For a final settlement add --electricity-arrears, --water-arrears and/or --iwk-arrears in RM for exactly the covered services, net of earlier payments and credits. Use --utility-held for the actual remaining amount if the original deposit has changed. Do not enter unknown or disputed bills as zero. Omit settlement flags until verified. Use a separate manual reconciliation for partial statements, individual caps and other services.
- Use --solicitor-client landlord or --solicitor-client tenant only when confirmed. Show who actually pays the firm, its statutory tax collection and any contractual reimbursement. Leave the client open when uncertain. For a deposit-only question, calculate directly when signing inputs are unavailable.
- Read monthly_rent, move_in, legal_invoice, stamp_duty and utility_settlement separately. Flat fields and signing_subtotal are retained for compatibility only. Never add duplicated fields. If low and high coincide, quote once. Deduct only evidenced move-in credits from gross_before_credits, identifying the item and payment date. Show a credit balance separately if overpaid.
- --sst is the verified percentage on the professional fee. Omit if unknown. --extras is an inclusive RM amount of separately quoted disbursements, without previously counted costs. Never assume their tax treatment. Use --renewal only for an eligible landlord renewal on substantially unchanged terms. Get a quote for high-value renewals or bulk arrangements.
- Give each party's share using the agreement and statutory incidence separately. Under Act 378 check s 33 and Third Schedule item 8 for the lessee on the agreement and lessor on the counterpart, including any relevant contrary agreement. See [LHDNM, Garis Panduan Pengenaan Duti Setem bagi Surat Cara yang Tertakluk kepada Jadual Pertama Akta Setem 1949, LHDN.AG.600-1/10/3](https://www.hasil.gov.my/wp-content/uploads/garis-panduan-pengenaan-duti-setem-jadual-pertama-as-1949.pdf), Butiran 49, paras 1.2–1.3, 2.1–2.2 and 3.1–3.2, printed pp 4–7. Never allocate all fees to one party without checking. Distinguish the party represented by the solicitor from any reimbursement.

## Workings and authorities

1. From 1 January 2025, for the ordinary case, annualise monthly rent × 12, round the number of RM250 blocks upwards once, then multiply by the band rate. Up to 12 months RM1, 13–36 RM3, 37–60 RM5, above 60 or indefinite RM7. Apply the RM10 minimum to the original. A qualifying counterpart after full duty on the original generally costs RM10 here. Never multiply by the number of years or deduct RM2,400. Cite Malaysia, [Stamp Act 1949 (Act 378), AGC text as at 1 Jan 2026](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3345938_BI/Act%20378%20%28online%202026%29.pdf), ss 12, 36CB, First Schedule items 34 and 49(a), and [Finance Act 2024 (Act 862)](https://moore.com.my/taxflash/Finance-Act-2024.pdf), ss 23(1), 25, 27(e)(i), pp 21–25 (mirror). Check later amendments.
2. For Peninsular work check [Solicitors’ Remuneration Order 2023, P.U. (A) 207, 12 July 2023](https://www.malaysianbar.org.my/cms/upload_files/document/Solicitors%20Remuneration%20Order%202023.pdf), paras 2(b), 6 and Second Schedule, pp 36–37, rules 1–6. Up to RM10,000 monthly, tenancy 30% (minimum RM500), lease 60% (minimum RM1,000). Above RM10,000 show the full monthly rent range of 15–25% or 30–50% respectively. Check other consideration including furniture hire or service charges and highest ascertainable varying rent for this scale. The duty basis can differ. For qualifying landlord work under rule 5 apply half the scale subject to its minimum. Do not generalise that adjustment to tenant representation or imply a discretionary discount. See [Malaysian Bar, Circular 024/2026, 20 Jan 2026](https://www.malaysianbar.org.my/cms/upload_files/document/Circular%20No%20024-2026.pdf).
3. Confirm taxable status, current order, invoice and rate with [Royal Malaysian Customs Department, MySST, FAQ Service Tax](https://mysst.customs.gov.my/faq-services-tax/). The 8% example is conditional. Keep tax on professional services separate from rental tax questions.
4. Verify submission, assessment, payment, stamping and retention separately. Obtain signing location, first receipt in Malaysia where relevant, assessment date and filing status before computing deadlines or penalties. Check Act 378, ss 36, 41–42, 47, 47A and applicable transitional provisions, [HASiL, Manual Pengguna BNDS Sewa/Pajakan (STS), steps 9–14](https://stamps.hasil.gov.my/stamps/files/announcement/1766953180.pdf) and [MyTax](https://mytax.hasil.gov.my/). Do not rely on an old portal link. Do not assume an unstamped agreement is automatically void. Check s 52 and cure options.

## Example with separate payments

Illustration for a new 24-month tenancy at RM500 monthly. Assumptions are two months of security, half a month for pooled utilities, one prepaid month, no other deposits or credits, one stamped counterpart, landlord instructing the firm, taxable fee at 8% and no reimbursement agreement. These are negotiable/example inputs, not prescribed deposit amounts. Disbursements are unknown.

    python scripts/costs.py --signed 2026-12-16 --rent 500 --months 24 --copies 1 --kind tenancy --solicitor-client landlord --security-months 2 --utility-months 0.5 --utility-covers electricity water iwk --advance-months 1 --other 0 --sst 8

**Monthly rent.** Tenant pays landlord RM500 for each rental month. The first month is credited from advance rent. The next payment is for month two on the contractual due date.

**Tenant pays landlord before handover**

| Item | Calculation | RM | Treatment |
|---|---|---:|---|
| Security | 2 months × RM500 | 1,000.00 | Refundable less authorised deductions |
| Utility deposit | 0.5 month × RM500 | 250.00 | One refundable fund for agreed electricity, water and IWK bills |
| Deposits held | RM1,000 + RM250 | 1,250.00 | Subtotal only |
| First month's rent | 1 month × RM500 | 500.00 | Credited to month one |
| Due to landlord | RM1,250 + RM500 less RM0 received | **1,750.00** | Excludes all third-party costs |

**Signing payments only**

| Payer | Recipient | Calculation | RM |
|---|---|---|---:|
| Landlord | Law firm | Greater of 30% × RM500 and RM500 minimum | 500.00 |
| Landlord | Law firm collecting service tax | 8% × RM500, if applicable | 40.00 |
| Tenant | HASiL | Original, RM6,000 yearly ÷ RM250 = 24 blocks × RM3 | 72.00 |
| Landlord | HASiL | 1 stamped counterpart × RM10 | 10.00 |

The firm receives RM540 before disbursements. HASiL receives RM82. The landlord pays RM550 and the tenant pays RM72 in signing costs under these assumptions. A firm collecting stamp duty passes it on. Count it once.

**At exit.** Use the [utility reconciliation example](utilities.md). No refund is due at signing merely because deposits are refundable. For the earlier RM2,000 example, the signing amounts are RM106 to HASiL and RM648 to the firm before extras. Recheck all sources as of the relevant date.
