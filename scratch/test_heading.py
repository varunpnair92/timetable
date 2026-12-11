import xlsxwriter

workbook = xlsxwriter.Workbook('test.xlsx')
ws = workbook.add_worksheet('Test')

# formats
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
})
title_fmt = workbook.add_format({
    "bold": True, "font_size": 14, "align": "center", "valign": "vcenter"
})

last_col = 'I'
ws.insert_image("A1", "static/fisat_logo.png", {"x_scale": 0.3, "y_scale": 0.3})

# If we just merge B1:last_col, wait, if A1 is not merged, it stays 1 column wide.
# A1 column width is 7. B:I width is 11.
ws.set_column("A:A", 7)
ws.set_column(f"B:{last_col}", 11)

ws.merge_range(f"B1:{last_col}1", "FISAT®", fisat_fmt)
ws.merge_range(f"B2:{last_col}2", "FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY", sub_fmt)
ws.merge_range(f"B3:{last_col}3", "AUTONOMOUS", auto_fmt)
ws.merge_range(f"A4:{last_col}4", "LAB TIMETABLE FOR B.TECH (DEC 2025 – MAY 2025)", title_fmt)
ws.merge_range(f"A5:{last_col}5", "LAB : CCF", title_fmt)

workbook.close()
