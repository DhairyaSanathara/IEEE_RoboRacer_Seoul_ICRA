# Funding proposal, rev 2 (14 Dec 2026, evening)

This revision replaces the morning brief, budget and options pages. It covers the decisions made during the day:
- **Car:** Traxxas Slash 4x4 VXL Ultimate 68277-4 from Wheelspin Models UK, an authorised Traxxas dealer, at GBP 465.83 export price (GBP 1 = Rs 120.73). FedEx collects it on Ahmedabad University's own account, and the University is the importer of record. Landed: Rs 1,42,907 (freight Rs 15,000 estimate, duty 100.6% on goods + freight). FedEx clearance is about Rs 3,800 more, so Phase 1 = Rs 1,46,707, inside the Rs 1.5 lakh working cap.
- **Full need-to-buy list:** taken from the Parts & Purchases Register (Google Sheet 1cMwzv4QJkzRh7gpdcWa-ltXD83lQ9x1Wh-_aZ-euHi4, "All parts by price" tab, snapshot 14 Dec). It has 63 lines and comes to Rs 3,95,980, or Rs 3,99,780 with clearance. Phase 2 (Must items) is Rs 1,59,374 and Phase 3 (Should items) is Rs 93,699.

| File | What |
|---|---|
| `AU_RoboRacer_ICRA2027_Funding_Proposal_Rev2_5pages.pdf` | The single file to submit: the 1-page brief plus the 4-page proposal |
| `AU_RoboRacer_ICRA2027_Brief_1page_Rev2.pdf` | The one-pager on its own |
| `AU_RoboRacer_ICRA2027_Proposal_4pages_Rev2.pdf` | The proposal: competition, why, team, car and dealer, legal procurement route and customs, phased budget, risks, approval, annex of links, and the full parts list |

The customs reference and talking points from the morning (in the parent folder) are still valid, but their worked example uses the VXL HD.

To rebuild: `reg.py` holds the register snapshot. Run gen (see `source/`), which joins `head.html` and the `tail_tpl.html` template into proposal.html, then run `node pdfp.js proposal`.
