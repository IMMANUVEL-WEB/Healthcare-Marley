import frappe

def run():
    frappe.init(site="HMIS.local", sites_path="/home/imman/frappe-bench-v16/sites")
    frappe.connect()
    print("DEPARTMENTS:", frappe.db.get_all("Medical Department", fields=["name", "department", "show_in_portal"]))
    print("PRACTITIONERS:", frappe.db.get_all("Healthcare Practitioner", fields=["name", "practitioner_name", "show_in_portal"]))
    settings = frappe.get_single("Healthcare Settings")
    print("SETTINGS: collect_payment =", settings.collect_payment, ", show_diagnostics =", settings.show_diagnostics_tab)

if __name__ == "__main__":
    run()
