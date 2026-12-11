import re

with open('fisat/views.py', 'r') as f:
    content = f.read()

# For timetableexcel
# 1. Update formats to include text_wrap for institute_fmt
content = content.replace('    institute_fmt = workbook.add_format({', '    institute_fmt = workbook.add_format({\n        "text_wrap": True,')

# 2. Extract GET params
timetableexcel_def = 'def timetableexcel(request):\n    dp = get_current_period(request)\n    heading_style = request.GET.get("heading", "new")\n    orientation = request.GET.get("orientation", "landscape")'
content = content.replace('def timetableexcel(request):\n    dp = get_current_period(request)', timetableexcel_def)

# 3. Apply orientation
landscape_str = '''        ws.set_paper(9)                # A4
        ws.set_landscape()             # Landscape orientation'''

orientation_code = '''        ws.set_paper(9)                # A4
        if orientation == "portrait":
            ws.set_portrait()
        else:
            ws.set_landscape()'''
content = content.replace(landscape_str, orientation_code)

# 4. Apply heading style for timetableexcel
new_heading_str = '''        # ========== INSTITUTE HEADER ==========
        ws.merge_range(f"A1:{last_col}1",
                       """FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)
                        (Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)
                        LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)""",institute_fmt)'''

old_and_new_heading_code = '''        # ========== INSTITUTE HEADER ==========
        if heading_style == "old":
            ws.merge_range(f"A1:{last_col}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)", institute_fmt)
            ws.merge_range(f"B2:{last_col}2", "(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)", address_fmt)
            ws.merge_range(f"B3:{last_col}3", "LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", title_fmt)
        else:
            ws.merge_range(f"A1:{last_col}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)\\n(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)\\nLAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", institute_fmt)'''

content = content.replace(new_heading_str, old_and_new_heading_code)


# For timetableexcel_combined
# 1. Extract GET params
timetableexcel_combined_def = 'def timetableexcel_combined(request):\n    dp = get_current_period(request)\n    heading_style = request.GET.get("heading", "new")\n    orientation = request.GET.get("orientation", "landscape")'
content = content.replace('def timetableexcel_combined(request):\n    dp = get_current_period(request)', timetableexcel_combined_def)

# 2. Add orientation code for combined
combined_ws_setup = '    ws = workbook.add_worksheet("Combined Labs")'
combined_ws_setup_with_orientation = '''    ws = workbook.add_worksheet("Combined Labs")
    ws.set_paper(9)
    if orientation == "portrait":
        ws.set_portrait()
    else:
        ws.set_landscape()
    ws.center_horizontally()
    ws.center_vertically()
    ws.fit_to_pages(1, 1)
    ws.set_margins(left=0.3, right=0.3, top=0.5, bottom=0.5)'''
content = content.replace(combined_ws_setup, combined_ws_setup_with_orientation)

# 3. Apply heading style for timetableexcel_combined
combined_heading_str = '''    # ===== SINGLE ROW HEADER =====
    ws.merge_range(f"A1:{last_col_letter}1",
        "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)",
        institute_fmt)
    ws.merge_range(f"B2:{title_end_letter}2",
        "(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)",
        address_fmt)
    ws.merge_range(f"B3:{title_end_letter}3",
        "COMBINED LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)",
        title_fmt)'''

combined_old_and_new_heading_code = '''    # ===== SINGLE ROW HEADER =====
    if heading_style == "old":
        ws.merge_range(f"A1:{last_col_letter}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)", institute_fmt)
        ws.merge_range(f"B2:{title_end_letter}2", "(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)", address_fmt)
        ws.merge_range(f"B3:{title_end_letter}3", "COMBINED LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", title_fmt)
    else:
        ws.merge_range(f"A1:{last_col_letter}1", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)\\n(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)\\nCOMBINED LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", institute_fmt)'''

content = content.replace(combined_heading_str, combined_old_and_new_heading_code)

with open('fisat/views.py', 'w') as f:
    f.write(content)

print("Patch applied to views.py")
