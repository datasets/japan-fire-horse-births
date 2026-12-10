# Provenance

Retrieved 2026-12-10. Exact URLs, retrieval date and SHA-256 hashes are in sources.json. PDFs and extracted text are frozen together. Run `python3 scripts/build.py` from the dataset package (requires Poppler `pdftotext`) to reproduce the two CSVs and calculations; run `node japan-fire-horse-make-charts.mjs` with the pinned parent `stories/package.json` dependencies to rebuild SVGs.

- historical-2025.pdf: MHLW annual overview, Table 1, 1947–2025. Retain 1947–2024; replace provisional 2025 using the final release.
- annual-2025.pdf: MHLW 2025 final annual release, November 2026 edition; national births final 671,270. Introduction defines Japanese events occurring in Japan. The annual table's geographic footnote excludes Okinawa 1947–1972.
- preliminary-2026-09.pdf: MHLW September 2026 preliminary release, November 24, 2026. Page1 defines survey-form coverage; page 2 Table 1 gives matched January–September totals.

## Terms

MHLW's terms page adopts the Public Data License 1.0; the Digital Agency's licence section 1.7(3) expressly permits use under CC-BY 4.0. Saved mhlw-terms.html and public-data-license.html preserve both statements. Numerical data are also stated to be outside copyright protection in section 1. Source: Ministry of Health, Labour and Welfare (MHLW), Japan. Extraction, translation of labels, calculations and charts by DataHub; these changes are not the ministry's original presentation. Packaged tabular data use CC-BY-4.0 with MHLW attribution.

