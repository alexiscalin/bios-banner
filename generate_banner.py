from html2image import Html2Image
import datetime

# Browser path, use which to find the path
browser_path = '/usr/bin/helium'

# Initialize Html2Image
hti = Html2Image(browser_executable=browser_path, size=(1584, 396))

print("Fetching current time...")
now = datetime.datetime.now()

# Format the time and date to match classic BIOS bracket syntax
current_time = now.strftime("[%H:%M:%S]")
current_date = now.strftime("[%d/%m/%Y]")

print("Reading HTML template...")
with open('bios-banner.html', 'r', encoding='utf-8') as file:
    html_content = file.read()

# Swap the html placeholders with the real time
html_content = html_content.replace('{{SYS_DATE}}', current_date)
html_content = html_content.replace('{{SYS_TIME}}', current_time)


print("Compiling BIOS banner...")

# Save as png
hti.screenshot(
    html_str=html_content, 
    save_as='bios_banner.png'
)

print("Success! Saved as bios_banner.png")