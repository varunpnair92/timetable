import re

with open('fisat/views.py', 'r') as f:
    content = f.read()

# Add new formats at the top of timetableexcel
new_formats = """    institute_fmt = workbook.add_format({
        "text_wrap": True,
        "bold": True, "font_size": 20,
        "align": "center", "valign": "vcenter"
    })
    
    # PDF Style Formats
    fisat_fmt = workbook.add_format({
        "bold": True, "font_size": 24, "font_name": "Times New Roman",
        "font_color": "#2e3192", "align": "center", "valign": "vcenter"
    })
    sub_fmt = workbook.add_format({
        "bold": True, "font_size": 12, "font_name": "Times New Roman",
        "font_color": "#2e3192", "align": "center", "valign": "vcenter"
    })
    auto_fmt = workbook.add_format({
        "bold": True, "font_size": 11, "font_name": "Arial",
        "font_color": "#f26522", "align": "center", "valign": "vcenter"
    })"""
content = re.sub(r'    institute_fmt = workbook.add_format\(\{\n        "text_wrap": True,\n        "bold": True, "font_size": 20,\n        "align": "center", "valign": "vcenter"\n    \}\)', new_formats, content, count=1)

# Modify timetableexcel heading logic
old_and_new_heading_code = '''        if heading_style == "old":
            ws.merge_range(f"A1:{last_col}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)", institute_fmt)
            ws.merge_range(f"B2:{last_col}2", "(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)", address_fmt)
            ws.merge_range(f"B3:{last_col}3", "LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", title_fmt)
        else:
            ws.merge_range(f"A1:{last_col}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)\\n(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)\\nLAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", institute_fmt)'''

new_heading_logic = '''        if heading_style == "pdf":
            ws.merge_range(f"B1:{last_col}1", "FISAT®", fisat_fmt)
            ws.merge_range(f"B2:{last_col}2", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY", sub_fmt)
            ws.merge_range(f"B3:{last_col}3", "AUTONOMOUS", auto_fmt)
            ws.merge_range(f"A4:{last_col}4", "LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", title_fmt)
            # The LAB NAME HEADER is rendered after this, but we need to push it down
            # Actually, the lab header is merged at A4 normally. We need to shift it to A5 if heading_style is pdf.
        elif heading_style == "old":
            ws.merge_range(f"A1:{last_col}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)", institute_fmt)
            ws.merge_range(f"B2:{last_col}2", "(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)", address_fmt)
            ws.merge_range(f"B3:{last_col}3", "LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", title_fmt)
        else:
            ws.merge_range(f"A1:{last_col}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)\\n(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)\\nLAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", institute_fmt)'''

content = content.replace(old_and_new_heading_code, new_heading_logic)

# Shift Lab Header for PDF style
lab_header_orig = '        # ⭐⭐⭐ LAB NAME HEADER MERGED ABOVE HOURS ⭐⭐⭐\n        ws.merge_range(f"A4:{last_col}4", f"CCF : {lab}", lab_header_fmt)'
lab_header_new = '''        # ⭐⭐⭐ LAB NAME HEADER MERGED ABOVE HOURS ⭐⭐⭐
        if heading_style == "pdf":
            ws.merge_range(f"A5:{last_col}5", f"CCF : {lab}", lab_header_fmt)
            table_row_start = 5
        else:
            ws.merge_range(f"A4:{last_col}4", f"CCF : {lab}", lab_header_fmt)
            table_row_start = 4'''
content = content.replace(lab_header_orig, lab_header_new)

# Shift Table Header
table_header_orig = '''        # ========== TABLE HEADER ==========
        ws.write(4, 0, "Day", header_fmt)
        for c, h in enumerate(hours):
            ws.write(4, c + 1, h, header_fmt)

        row = 5'''
table_header_new = '''        # ========== TABLE HEADER ==========
        ws.write(table_row_start, 0, "Day", header_fmt)
        for c, h in enumerate(hours):
            ws.write(table_row_start, c + 1, h, header_fmt)

        row = table_row_start + 1'''
content = content.replace(table_header_orig, table_header_new)


# Now do the same for timetableexcel_combined

# Find where institute_fmt is defined in timetableexcel_combined
new_formats_combined = """    institute_fmt = workbook.add_format({
        "text_wrap": True,
        "bold": True, "font_size": 20,
        "align": "center", "valign": "vcenter"
    })
    
    # PDF Style Formats
    fisat_fmt = workbook.add_format({
        "bold": True, "font_size": 24, "font_name": "Times New Roman",
        "font_color": "#2e3192", "align": "center", "valign": "vcenter"
    })
    sub_fmt = workbook.add_format({
        "bold": True, "font_size": 12, "font_name": "Times New Roman",
        "font_color": "#2e3192", "align": "center", "valign": "vcenter"
    })
    auto_fmt = workbook.add_format({
        "bold": True, "font_size": 11, "font_name": "Arial",
        "font_color": "#f26522", "align": "center", "valign": "vcenter"
    })"""
# Only replace if it doesn't already have text_wrap (or replace the exact block). In timetableexcel_combined, it's defined as:
content = re.sub(r'    institute_fmt = workbook\.add_format\(\{"bold": True, "font_size": 20,\n                                         "align": "center", "valign": "vcenter"\}\)', new_formats_combined, content, count=1)


combined_old_and_new_heading_code = '''    if heading_style == "old":
        ws.merge_range(f"A1:{last_col_letter}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)", institute_fmt)
        ws.merge_range(f"B2:{title_end_letter}2", "(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)", address_fmt)
        ws.merge_range(f"B3:{title_end_letter}3", "COMBINED LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", title_fmt)
    else:
        ws.merge_range(f"A1:{last_col_letter}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)\\n(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)\\nCOMBINED LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", institute_fmt)'''

combined_new_heading_logic = '''    if heading_style == "pdf":
        ws.merge_range(f"B1:{last_col_letter}1", "FISAT®", fisat_fmt)
        ws.merge_range(f"B2:{title_end_letter}2", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY", sub_fmt)
        ws.merge_range(f"B3:{title_end_letter}3", "AUTONOMOUS", auto_fmt)
        ws.merge_range(f"A4:{title_end_letter}4", "COMBINED LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", title_fmt)
    elif heading_style == "old":
        ws.merge_range(f"A1:{last_col_letter}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)", institute_fmt)
        ws.merge_range(f"B2:{title_end_letter}2", "(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)", address_fmt)
        ws.merge_range(f"B3:{title_end_letter}3", "COMBINED LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", title_fmt)
    else:
        ws.merge_range(f"A1:{last_col_letter}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)\\n(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)\\nCOMBINED LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", institute_fmt)'''

content = content.replace(combined_old_and_new_heading_code, combined_new_heading_logic)

# Shift start_row
start_row_orig = '    start_row = 4'
start_row_new = '''    if heading_style == "pdf":
        start_row = 5
    else:
        start_row = 4'''
content = content.replace(start_row_orig, start_row_new)


with open('fisat/views.py', 'w') as f:
    f.write(content)

print("Patch applied to views.py for PDF style")
