import gspread
from google.oauth2.service_account import Credentials

# Define the scopes
scope = ["https://spreadsheets.google.com/feeds",
         "https://www.googleapis.com/auth/drive"]

# Load credentials
creds = Credentials.from_service_account_file("credentials.json", scopes=scope)

# Authorize gspread
client = gspread.authorize(creds)

# Open your sheet
sheet = client.open("Resume Data").sheet1

# Add a test row
sheet.append_row(["Mansi Tipre", "mansi@example.com", "9876543210"])

print("✅ Row added successfully!")
