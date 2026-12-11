with open("templates/dashboard.html", "r") as f:
    content = f.read()

# Add dl_doc_id hidden input
content = content.replace('<input type="hidden" id="dl_type" value="">', '<input type="hidden" id="dl_type" value="">\n            <input type="hidden" id="dl_doc_id" value="">')

# Fix showDownloadModal to check if dl_type_container exists (it doesn't in dashboard.html, but just to be safe and avoid errors)
old_js = """    // Hide download type selector if it's a specific custom doc
    if (type === 'custom_doc') {
        document.getElementById('dl_type_container').style.display = 'none';
    } else {
        document.getElementById('dl_type_container').style.display = 'block';
    }"""
    
new_js = """    // Hide download type selector if it's a specific custom doc
    var typeContainer = document.getElementById('dl_type_container');
    if (typeContainer) {
        if (type === 'custom_doc') {
            typeContainer.style.display = 'none';
        } else {
            typeContainer.style.display = 'block';
        }
    }"""
content = content.replace(old_js, new_js)

with open("templates/dashboard.html", "w") as f:
    f.write(content)

print("Fixed dashboard.html")
