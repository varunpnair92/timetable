import re

with open("fisat/views.py", "r") as f:
    content = f.read()

# Replace the os.path.dirname hack with settings.BASE_DIR
content = content.replace('import os\n        logo_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "fisat_logo.png")', 'import os\n        from django.conf import settings\n        logo_path = os.path.join(settings.BASE_DIR, "static", "fisat_logo.png")')
content = content.replace('import os\n    logo_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "fisat_logo.png")', 'import os\n    from django.conf import settings\n    logo_path = os.path.join(settings.BASE_DIR, "static", "fisat_logo.png")')

# Let's also adjust row heights and merges for "new" and "old" to make them distinctly different.
# For "old":
# Row 1: FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)
# Row 2: (Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)

# For "new":
# Row 1-3: Logo on left, FISAT on right, FEDERAL INSTITUTE... on right. Basically same as PDF!

# For PDF:
# Let's just make "new" and "pdf" do exactly the same thing, so the user gets the logo for both.
content = content.replace('if heading_style == "pdf":', 'if heading_style in ["pdf", "new"]:')

with open("fisat/views.py", "w") as f:
    f.write(content)

print("Patched fisat/views.py")
