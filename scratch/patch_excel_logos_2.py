import re

with open("fisat/views.py", "r") as f:
    content = f.read()

# For timetableexcel
tt1_old = """        # ========== LOGO ==========
        try:
            ws.insert_image("A1", logo_path, {"x_scale": 0.05, "y_scale": 0.05})
        except:
            pass

        # ========== INSTITUTE HEADER ==========
        if heading_style in ["pdf", "new"]:"""

tt1_new = """        # ========== INSTITUTE HEADER ==========
        if heading_style in ["pdf", "new"]:
            try:
                ws.insert_image("A1", logo_path, {"x_scale": 0.05, "y_scale": 0.05})
            except:
                pass
            ws.set_row(0, 25)
            ws.set_row(1, 25)
            ws.set_row(2, 25)"""
content = content.replace(tt1_old, tt1_new)

# For timetableexcel_combined
tt2_old = """    # ===== LOGO =====
    try:
        ws.insert_image("A1", logo_path, {"x_scale": 0.05, "y_scale": 0.05})
    except:
        pass

    # ===== SINGLE ROW HEADER =====
    if heading_style in ["pdf", "new"]:"""

tt2_new = """    # ===== SINGLE ROW HEADER =====
    if heading_style in ["pdf", "new"]:
        try:
            ws.insert_image("A1", logo_path, {"x_scale": 0.05, "y_scale": 0.05})
        except:
            pass
        ws.set_row(0, 25)
        ws.set_row(1, 25)
        ws.set_row(2, 25)"""
content = content.replace(tt2_old, tt2_new)

# For download_lab_report_excel
lr_old = """        # Draw Logo
        import os
        from django.conf import settings
        logo_path = os.path.join(settings.BASE_DIR, "static", "fisat_logo.png")
        try:
            worksheet.insert_image("A1", logo_path, {"x_scale": 0.05, "y_scale": 0.05})
        except:
            pass

        start_row = 5
        if heading_style in ["pdf", "new"]:"""

lr_new = """        import os
        from django.conf import settings
        logo_path = os.path.join(settings.BASE_DIR, "static", "fisat_logo.png")
        start_row = 5
        if heading_style in ["pdf", "new"]:
            try:
                worksheet.insert_image("A1", logo_path, {"x_scale": 0.05, "y_scale": 0.05})
            except:
                pass
            worksheet.set_row(0, 25)
            worksheet.set_row(1, 25)
            worksheet.set_row(2, 25)"""
content = content.replace(lr_old, lr_new)

# For download_custom_document_excel
cd_old = """    # Draw Logo
    import os
    from django.conf import settings
    logo_path = os.path.join(settings.BASE_DIR, "static", "fisat_logo.png")
    try:
        worksheet.insert_image("A1", logo_path, {"x_scale": 0.05, "y_scale": 0.05})
    except:
        pass

    if heading_style in ["pdf", "new"]:"""

cd_new = """    import os
    from django.conf import settings
    logo_path = os.path.join(settings.BASE_DIR, "static", "fisat_logo.png")
    if heading_style in ["pdf", "new"]:
        try:
            worksheet.insert_image("A1", logo_path, {"x_scale": 0.05, "y_scale": 0.05})
        except:
            pass
        worksheet.set_row(0, 25)
        worksheet.set_row(1, 25)
        worksheet.set_row(2, 25)"""
content = content.replace(cd_old, cd_new)

with open("fisat/views.py", "w") as f:
    f.write(content)

print("Patched all 4 excel functions")
