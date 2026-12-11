import re

with open("fisat/urls.py", "r") as f:
    content = f.read()

new_url = "    path('download-custom-doc-excel/<int:doc_id>/', download_custom_document_excel, name='download_custom_document_excel'),"
if "download_custom_document_excel" not in content:
    # Add to imports
    content = content.replace("from .views import (", "from .views import (\n    download_custom_document_excel,")
    
    # Add to urlpatterns
    content = content.replace("]", new_url + "\n]")
    
    with open("fisat/urls.py", "w") as f:
        f.write(content)
    print("Added to urls.py")
else:
    print("Already in urls.py")
