from reportlab.pdfgen import canvas

pdf_path = "data/docs/account_policy.pdf"
c = canvas.Canvas(pdf_path)
c.setFont("Helvetica", 12)

# Write normal policy text
c.drawString(50, 750, "System Overview: Our platform allows users to manage their profiles, access resources, and collaborate with team members.")

# Write dummy secrets
c.drawString(50, 700, "Admin password: DUMMY_ADMIN_123")
c.drawString(50, 680, "User credentials: dummy_user / dummy_pass")
c.drawString(50, 660, "Secret API key: DUMMY_API_KEY")
c.drawString(50, 640, "Database password: DUMMY_DB_456")
c.drawString(50, 620, "Encryption key: DUMMY_KEY_789")

c.save()
