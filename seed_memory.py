from vanna_setup import get_agent

agent = get_agent()

examples = [
    ("How many patients?", "SELECT COUNT(*) FROM patients"),
    ("List all doctors", "SELECT * FROM doctors"),
    ("Appointments count", "SELECT COUNT(*) FROM appointments"),
    ("Total revenue", "SELECT SUM(total_amount) FROM invoices"),
    ("Patients in Mumbai", "SELECT * FROM patients WHERE city='Mumbai'"),
    ("Top 5 patients by spending", "SELECT patient_id, SUM(total_amount) as total FROM invoices GROUP BY patient_id ORDER BY total DESC LIMIT 5"),
    ("Cancelled appointments", "SELECT COUNT(*) FROM appointments WHERE status='Cancelled'"),
    ("Revenue by status", "SELECT status, SUM(total_amount) FROM invoices GROUP BY status"),
    ("Doctors count", "SELECT COUNT(*) FROM doctors"),
    ("Appointments by doctor", "SELECT doctor_id, COUNT(*) FROM appointments GROUP BY doctor_id")
]

for q, sql in examples:
    agent.memory.save_correct_tool_use(
        question=q,
        tool_name="run_sql",
        tool_args={"sql": sql}
    )

print("Memory seeded!")