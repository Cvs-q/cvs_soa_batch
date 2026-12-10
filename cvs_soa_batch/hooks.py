app_name = "cvs_soa_batch"
app_title = "CVS SOA Batch"
app_publisher = "Iftikhar Hussain Syed"
app_description = "CVS project-wise Statement of Account option for Process Statement Of Accounts"
app_email = "iftikhar.hussain@cvshvac.com"
app_license = "Proprietary"

required_apps = ["erpnext"]

# Extend the existing form (no new doctype, ERPNext core untouched)
doctype_js = {"Process Statement Of Accounts": "public/js/process_statement_of_accounts.js"}

after_install = "cvs_soa_batch.setup.after_install"
after_migrate = "cvs_soa_batch.setup.after_migrate"

doc_events = {"Process Statement Of Accounts": {"before_validate": "cvs_soa_batch.overrides.before_validate"}}

override_whitelisted_methods = {
	"erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.download_statements": "cvs_soa_batch.overrides.download_statements",
	"erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.send_emails": "cvs_soa_batch.overrides.send_emails",
}

# Saved PDFs sit under Home/Statements of Account/<Company>/ and follow Company access
has_permission = {"File": "cvs_soa_batch.soa_batch.file_has_permission"}
permission_query_conditions = {"File": "cvs_soa_batch.soa_batch.file_permission_query_conditions"}
