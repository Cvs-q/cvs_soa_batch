# cvs_soa_batch

Adds a third Report option, **CVS Statement of Account (Projectwise)**, to ERPNext's existing
**Process Statement Of Accounts** form. Standalone test app: ERPNext core and `cvs_internal_improvements`
are untouched.

## How it works
- `setup.py` (install + every migrate): Property Setters add the Report option and make **Posting Date**
  (shown as "Statement Date") available/mandatory in CVS mode. Idempotent, no core edits.
- `public/js/process_statement_of_accounts.js` (via `doctype_js`): in CVS mode replaces Download / Send Emails
  with **Generate & Download** and **Download Saved Statements**.
- `soa_batch.py`: `start_batch` (checks permissions, queues a long job, one active run per company+date),
  `run_batch` (one PDF per customer via `frappe.desk.query_report.run` of the installed
  "Statement of Account" report), `download_batch` (one PDF, or a ZIP), File permission hooks that keep
  `Home/Statements of Account/<Company>/...` limited to users allowed that Company.
- `overrides.py`: the stock `download_statements` / `send_emails` refuse CVS records; auto-email is forced off for
  CVS records (so the scheduler never picks them up).
- Files: private, attached to the Customer, `Home/Statements of Account/<Company>/<Statement Date>/SOA_<ABBR>_<Customer>_<date>.pdf`.

## Dependencies
- ERPNext with "Process Statement Of Accounts"; the report **Statement of Account** (shipped by
  `cvs_internal_improvements` or the older `statement_of_account` app, whichever the Report record's module points to).
- The report reads `Payment Entry.workflow_state` (PDC exclusion), so Payment Entry needs that field (a Workflow on it
  creates it; the local demo site needed a Custom Field).
- wkhtmltopdf with patched Qt (letterhead header/footer and "Page x of y").

## Install on cvsdev.m.frappe.cloud
1. Push this repo to GitHub; in the Frappe Cloud bench add app `cvs_soa_batch` (branch `main`), deploy, install on the dev site.
2. Install runs `after_install`; each migrate re-applies the customization.
3. Do not uninstall `statement_of_account`; check which app owns the report: Desk > Report > Statement of Account > Module.
