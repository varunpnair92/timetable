with open("fisat/views.py", "r") as f:
    content = f.read()

orig_extract = """        lab_name = request.POST.get("lab_name")
        start_date = request.POST.get("start_date", "")
        end_date = request.POST.get("end_date", "")
        report_heading = request.POST.get("report_heading", "").strip()"""

new_extract = """        lab_name = request.POST.get("lab_name")
        start_date = request.POST.get("start_date", "")
        end_date = request.POST.get("end_date", "")
        report_heading = request.POST.get("report_heading", "").strip()
        heading_style = request.POST.get("heading_style", "new")
        orientation = request.POST.get("orientation", "landscape")"""

content = content.replace(orig_extract, new_extract)

orig_context = """            "start_date": start_date,
            "end_date": end_date,
            "report_heading": report_heading,
            "final_heading": final_heading"""

new_context = """            "start_date": start_date,
            "end_date": end_date,
            "report_heading": report_heading,
            "final_heading": final_heading,
            "heading_style": heading_style,
            "orientation": orientation"""

content = content.replace(orig_context, new_context)

with open("fisat/views.py", "w") as f:
    f.write(content)

print("Updated generate_lab_report_view")
