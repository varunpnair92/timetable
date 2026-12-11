with open("templates/lab_report_generator.html", "r") as f:
    content = f.read()

new_fields = """                <div class="form-group" style="margin-bottom: 0;">
                    <label for="heading_style">Heading Style</label>
                    <select id="heading_style" name="heading_style" class="form-input">
                        <option value="new" {% if heading_style == 'new' %}selected{% endif %}>New Heading</option>
                        <option value="old" {% if heading_style == 'old' %}selected{% endif %}>Old Heading</option>
                        <option value="pdf" {% if heading_style == 'pdf' %}selected{% endif %}>PDF Style Heading (Letterhead)</option>
                    </select>
                </div>
                <div class="form-group" style="margin-bottom: 0;">
                    <label for="orientation">Orientation</label>
                    <select id="orientation" name="orientation" class="form-input">
                        <option value="landscape" {% if orientation == 'landscape' %}selected{% endif %}>Landscape</option>
                        <option value="portrait" {% if orientation == 'portrait' %}selected{% endif %}>Portrait</option>
                    </select>
                </div>"""

content = content.replace('                <div class="form-group" style="margin-bottom: 0;">\n                    <label for="report_heading">Custom Heading (Optional)</label>', new_fields + '\n                <div class="form-group" style="margin-bottom: 0;">\n                    <label for="report_heading">Custom Heading (Optional)</label>')

with open("templates/lab_report_generator.html", "w") as f:
    f.write(content)
print("Updated lab_report_generator.html")
