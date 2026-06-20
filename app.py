from PyPDF2 import PdfReader, PdfWriter

pdf = PdfReader("sample.pdf")
writer = PdfWriter()

# Copy all pages
for page in pdf.pages:
    writer.add_page(page)

# Ask user for password
password = input("Enter password for PDF: ")

# Encrypt PDF
writer.encrypt(password)

# Save locked PDF
with open("locked_sample.pdf", "wb") as output_file:
    writer.write(output_file)

print("✅ PDF locked successfully!")
print("Saved as: locked_sample.pdf")