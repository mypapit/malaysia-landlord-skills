# Deposits, electricity risk and final bills

## Agree the amounts and scope

- Security deposit = monthly rent × agreed months of security. Ask how many months. List any fixed RM amount instead and show RM amount ÷ monthly rent as approximate months. Identify what the agreement permits, for example unpaid rent and documented damage beyond ordinary wear. Keep the opening inventory, photos, receipts and repair evidence. Do not treat it as automatic forfeiture or advance rent. Never deduct the same loss twice.
- Landlord-held utility deposit = monthly rent × agreed utility months, or the agreed fixed RM sum. Distinguish this private security from a provider's own account deposit payable to the provider and refundable under its terms. Identify any pooling or separate limits. Neither the rent multiple nor the deposit determines the bill itself.
- Check adequacy against recent comparable bills, high-use months, billing lag and the likely time to obtain final readings. Show assumptions. For example, RM200 monthly electricity + RM30 water + RM10 sewerage equivalent = RM240 a month. Two unsettled months could expose RM480. A RM250 fund leaves RM230 uncovered. This is a risk estimate, not a debt or compulsory deposit. Never invent tariff rates.
- Agreement allocation determines which party ultimately bears charges between landlord and tenant. Supplier terms and law govern whom the provider can pursue. Verify the named customer, applicable billing dates, actual invoice and provider rules for each account. Do not promise that a private clause shields the owner.

| Bill | Specify whether covered for the occupation period | Check separately |
|---|---|---|
| TNB electricity | Metered kWh charges, applicable recurring account charges, tariff adjustments and taxes after rebates and credits, if allocated to tenant | Exclude pre-existing debt, earlier undercharges and provider deposits. Investigate estimated readings, disputed adjustments, penalties, reconnection, meter damage or tampering separately. |
| Water operator | Metered consumption and any agreed minimum or standing charge as actually billed | Check leaks, shared meters, apportionment and any combined sewerage billing. Never charge twice. |
| Indah Water Konsortium (IWK) or local sewerage | Agreed sewerage service charges apportioned to the occupancy period | Identify whether billed separately or jointly. Check earlier arrears and actual service dates. IWK warns that the owner can remain liable if a tenant defaults. |

State who pays each supplier monthly, payment date and proof required. Exclude owner expenses, charges outside the covered period, duplicate items, and unrelated services such as internet unless expressly included. Treat penalties and exceptional charges separately only after verifying responsibility, evidence, contractual authority and legality.

## Electricity and meter safeguards

For closure requests involving an occupied home, disputed handover or expired agreement, apply [the TNB and water account analysis](post-expiry.md). Check the registered customer and current terms. Distinguish provider approval, effective closure and actual recovery of possession. Verify the basis for allocating consumption after expiry before claiming it from a former tenant.

1. Before handover check the current TNB customer and outstanding balance. Discuss TNB Change of Tenancy into the tenant's name. Verify acceptance and effective date rather than relying on an application. Record any provider deposit and its payer. If the account stays in the landlord's name, explain exposure to unpaid consumption and possible undercharges. Use authorised myTNB monitoring or request bills and receipts. Do not request login credentials.
2. At entry and exit jointly record the address, meter serial, visible reading in kWh, date and time, photograph of the display and external condition where safe and authorised, and both parties' acknowledgement. Record water separately. Document pre-existing discrepancies with TNB. Keep dated bills, readings, provider case references and any meter replacement record.
3. Each billing cycle check consumption and actual payments, not only receipt screenshots. Investigate sudden increases, implausibly low usage, serial mismatches, damaged seals or unexpected estimates. They do not prove wrongdoing. TNB warns that undercharges and replacement costs can arise in tampering cases. The registered customer may face a claim even if another person occupied the premises. A small private deposit may be insufficient.
4. If irregularities are suspected, do not touch, open, test, bypass or repair the meter or seals. Ask TNB to inspect through its official channels. Keep a report number, request the written findings, assessment period and calculation, and promptly dispute errors. Never accuse or deduct on suspicion. Obtain advice for disputed large recoveries. Never use disconnection to pressure payment or eviction.
5. At exit coordinate final readings and final bills, confirm account closure or transfer with the provider and record its effective date. Reconcile outstanding sums before releasing only the authorised reserve. Do not withhold the entire security deposit for an unissued utility bill.

## Final statement and shortfall

Use separate statements for security and utilities. For each bill show provider, dates, readings where relevant, tenant share, payments, credits, eligible unpaid balance, evidence and recipient. Track amounts the landlord advanced separately from the supplier balance. A payment by the landlord can support reimbursement but does not create a second charge. Use only verified obligations within the contract. Distinguish a voluntary estimate from a final statement.

- Available fund = deposit actually received + documented top-ups minus prior authorised applications and refunds.
- Eligible arrears = covered tenant charges less rebates, tenant payments and amounts already recovered. Reconcile any excess credits separately. Exclude disputed or unverified sums pending resolution.
- Applied = smaller of eligible arrears and available fund, subject to permitted deductions. Record exactly which invoices the landlord pays or has paid. Reconcile separate service caps independently.
- Tenant shortfall = max(eligible arrears minus amount applied, 0). The deposit does not cap the tenant's agreed liability. Pay an unpaid supplier directly or reimburse the landlord for amounts demonstrably advanced, as applicable. Give evidence, a payment deadline under the agreement, a dispute channel and receipts. Never collect twice.
- Refund to tenant = available fund minus authorised amount applied and any specifically permitted, documented temporary reserve. State the due date for the undisputed refund and a final accounting deadline. When bills arrive release unused reserves promptly. Do not move arrears to the security deposit without clear authority. Itemise each fund and show the total due back to the tenant after reconciliation.

Example with RM250 still held, all three bills covered, no prior credits or reserves and an agreed right of deduction. Add the following options to the RM500 calculation in [costs.md](costs.md).

    --utility-held 250 --electricity-arrears 310 --water-arrears 40 --iwk-arrears 20

RM310 + RM40 + RM20 = RM370. RM250 applied leaves RM120 for the tenant to pay and RM0 utility refund. If only RM160 was eligible, the landlord returns RM90 from this fund. If the separate RM1,000 security deposit is fully refundable, the landlord returns RM1,090 in the latter case. With no final bill, mark it pending and do not invent a zero. The calculator handles a single verified pool with no temporary reserve.

## Suggested contract wording

Adapt terms to the actual agreement. Set dates or periods with the parties. Do not add terms retroactively or treat a sample period as law.

**English**

The Tenant shall pay a security deposit of RM[amount], equal to [number] months of rent, and a separate utility deposit of RM[amount] calculated on [basis]. The Tenant shall pay the charges listed in the Schedule for [electricity, water and sewerage as agreed] during the tenancy when due and provide proof of payment. The Tenant shall not interfere with the meter or seals and shall promptly report suspected irregularities to the provider and the Landlord.

The Landlord may apply the utility deposit to documented, unpaid charges within the agreed scope and shall provide an itemised statement with supporting bills. The utility deposit does not limit the Tenant's liability for these charges. Within [number] days of receiving the statement and bills, the Tenant shall pay any outstanding shortfall to the provider or reimburse the Landlord for an amount already paid on the Tenant's behalf. No sum shall be recovered twice. The Landlord shall return the undisputed balance within [period] after handover. Any agreed reserve for pending bills shall be itemised and settled by [deadline]. Disputes shall follow [procedure].

**Bahasa Melayu**

Penyewa hendaklah membayar wang cagaran sewa sebanyak RM[amaun], bersamaan dengan [bilangan] bulan sewa, serta wang cagaran utiliti yang berasingan sebanyak RM[amaun] berdasarkan [asas pengiraan]. Penyewa hendaklah membayar caj [elektrik, air dan pembetungan seperti yang dipersetujui] yang disenaraikan dalam Jadual bagi tempoh sewaan pada tarikh yang ditetapkan dan mengemukakan bukti bayaran. Penyewa tidak boleh mengusik meter atau meterai dan hendaklah segera melaporkan sebarang kejanggalan kepada pembekal dan Tuan Rumah.

Tuan Rumah boleh menggunakan wang cagaran utiliti untuk menjelaskan caj tertunggak yang dipersetujui dan disokong oleh bukti. Tuan Rumah hendaklah memberikan penyata terperinci berserta bil berkaitan. Wang cagaran utiliti tidak mengehadkan tanggungan Penyewa terhadap caj tersebut. Dalam tempoh [bilangan] hari selepas menerima penyata dan bil, Penyewa hendaklah menjelaskan baki tunggakan kepada pembekal atau membayar balik amaun yang telah didahulukan oleh Tuan Rumah bagi pihak Penyewa. Amaun yang sama tidak boleh dituntut dua kali. Tuan Rumah hendaklah memulangkan baki yang tidak dipertikaikan dalam tempoh [tempoh] selepas penyerahan semula premis. Sebarang amaun yang dipersetujui untuk ditahan sementara menunggu bil akhir hendaklah diperincikan dan diselesaikan selewat-lewatnya pada [tarikh]. Sebarang pertikaian hendaklah diselesaikan mengikut [tatacara].

## Provider sources

Consulted 16 December 2026. Recheck the current supply contract, tariff and official guidance for the relevant property before advising. Cite the applicable agreement clauses separately.

- Tenaga Nasional Berhad, [Owner / Tenant Issues](https://www.tnb.com.my/faq/owner-tenant-issues/), protection against unpaid bills, and [Perform Change of Tenancy to Protect Landlords' Rights](https://www.tnb.com.my/announcements/perform-change-of-tenancy-to-protect-landlords-rights), 3 February 2021.
- Tenaga Nasional Berhad, [Meter Replacement (Due to meter tampering)](https://www.tnb.com.my/faq/meter-replacement-due-to-meter-tampering/), undercharges, replacement costs, landlord and tenant disputes and reporting, and [Safety Tips](https://www.tnb.com.my/residential/your-safety/electricity-theft/), registered consumer liability and reporting.
- Indah Water Konsortium, [Soalan-soalan Lazim, Pelanggan Domestik](https://www.iwk.com.my/my/domestic-customers), Tanggungjawab Pemilik Atau Penghuni Premis. Verify local water operator and any joint billing arrangements independently.
