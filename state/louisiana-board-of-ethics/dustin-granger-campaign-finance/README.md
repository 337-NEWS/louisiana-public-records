# Dustin Granger campaign finance archive

Retrieved December 1, 2026. The archive covers reports listed under Dustin Granger in the Louisiana Board of Ethics candidate filer indexes, including superseded reports and post-election filings. The manifest includes the document IDs, both indexes' metadata where available, reporting periods, filing URLs, PDF checksums, and extraction status. Special and election-day reports can have blank reporting periods in the index. Their reported entry dates appear in the transaction CSVs and the manifest. [Electronic filer index](https://ethics.la.gov/CampaignFinanceSearch/ViewEFiler.aspx?FilerID=CAN994838) · [Scanned filer index](https://ethics.la.gov/CampaignFinanceSearch/ViewScannedFiler.aspx?FilerID=250732)

| Location | Contents |
| --- | --- |
| `sources/` | Board PDFs, schedule CSV exports, and filer and report index HTML |
| `coverage_manifest.csv` | One row per indexed report ID |
| `coverage_flags.csv` | Reporting gaps, discrepancies, and reconciliation checks |
| `2021-senate/` and `2023-treasurer/` | Transaction CSVs by type for each campaign |
| `as_reported/` | Normalized source rows from every version, plus positive balance rows derived from the loan schedules |
| `deduplicated/` | One preferred row per matched current-report transaction or balance snapshot |

## Record handling

- `raw_row_id` identifies the Board report, schedule and export record. Row numbering starts at 2 after the header. A `/balance` suffix identifies a snapshot derived from that loan row. `source_pdf_page` is the one-based PDF page when the page could be identified uniquely. `transaction_id` links matched copies. The original Board export in `sources/` preserves verbatim values and columns.
- The Board's electronic index supplies amendment links. Rows in superseded filings remain in `as_reported`, including entries omitted or changed by a successor. The deduplicated view prefers current regular reports for matching entries. Matching uses campaign, type, normalized name, date and amount, with extra checks for expenditure purpose, in-kind descriptions and loan subtype. Same-report repeat occurrences are preserved.
- Loan rows distinguish funds received and funds loaned. A matching name, date and original principal across scopes shares a `related_loan_id`. Positive balances remain snapshots by reporting period and retain the payable or receivable status of the source schedule.
- Refunds and transfers are classified when the description identifies them. A wire transfer fee stays with expenditures. A header-only file indicates that the corresponding view has no rows for that type.
- Fields remain blank when the archive has no corresponding reported value. `incomplete_fields` lists absent core fields and missing contribution employer, occupation and committee information. Committee evidence records a marked PDF checkbox or an explicit committee or party name. The archive uses filer records and does not supplement personal fields from external sources.
- The Treasurer coverage gap for December 19–31, 2023 concerns current filings. The archived superseded Treasurer filing LA-120386 covers that period. Its entries remain in the Treasurer's `as_reported` data. The Board identifies Senate filing LA-120875 as its successor. [LA-120386](https://ethics.la.gov/CampaignFinanceSearch/ShowEForm.aspx?ReportID=120386) · [LA-120875](https://ethics.la.gov/CampaignFinanceSearch/ShowEForm.aspx?ReportID=120875)
