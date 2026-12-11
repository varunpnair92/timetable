with open("templates/dashboard.html", "r") as f:
    content = f.read()

# 1. Update Preview Modal HTML
old_modal_footer = """        <div class="modal-footer" style="display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap;">
            <div style="display: flex; align-items: center; gap: 8px;">
                <input type="checkbox" id="repeat-header-print" checked style="cursor: pointer; width: 16px; height: 16px;">
                <label for="repeat-header-print" style="font-size: 0.85rem; font-weight: 600; color: var(--text-main); cursor: pointer; user-select: none;">Repeat Letterhead Header on each page (Print)</label>
            </div>"""

new_modal_footer = """        <div class="modal-footer" style="display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap;">
            <div style="display: flex; align-items: center; gap: 16px; flex-wrap: wrap;">
                <div style="display: flex; align-items: center; gap: 8px;">
                    <input type="checkbox" id="repeat-header-print" checked style="cursor: pointer; width: 16px; height: 16px;">
                    <label for="repeat-header-print" style="font-size: 0.85rem; font-weight: 600; color: var(--text-main); cursor: pointer; user-select: none;">Repeat Header (Print)</label>
                </div>
                <div style="display: flex; align-items: center; gap: 8px;">
                    <label for="preview-heading-style" style="font-size: 0.85rem; font-weight: 600; color: var(--text-main);">Heading Style:</label>
                    <select id="preview-heading-style" onchange="updatePreviewHeading()" style="padding: 4px; border-radius: 4px; border: 1px solid var(--border-color); font-size: 0.85rem;">
                        <option value="pdf">PDF Style (Letterhead)</option>
                        <option value="old">Old Heading (Simple text)</option>
                    </select>
                </div>
            </div>"""
content = content.replace(old_modal_footer, new_modal_footer)

# 2. Add updatePreviewHeading JS function
update_preview_js = """    function updatePreviewHeading() {
        const style = document.getElementById('preview-heading-style').value;
        const header = document.querySelector('#modalBody .letterhead-container');
        if (!header) return;
        
        if (style === 'pdf') {
            header.innerHTML = `
                <div class="letterhead-left">
                    <img src="{% static 'fisat_logo.png' %}" alt="FISAT Logo" class="letterhead-logo">
                    <div class="letterhead-text">
                        <h1>FISAT<span class="sup-reg">®</span></h1>
                        <div class="letterhead-sub">FEDERAL INSTITUTE OF<br>SCIENCE AND TECHNOLOGY</div>
                        <div class="letterhead-dept">
                            <span class="auto-text">AUTONOMOUS</span>
                        </div>
                    </div>
                </div>
            `;
        } else if (style === 'old') {
            header.innerHTML = `
                <div style="text-align: center; width: 100%;">
                    <h2 style="margin: 0; font-size: 20px; font-weight: bold; color: #000;">FEDERAL INSTITUTE OF SCIENCE AND TECHNOLOGY (FISAT)</h2>
                    <h4 style="margin: 5px 0 0 0; font-size: 14px; font-weight: normal; color: #000;">(Hormis Nagar, Mookkannoor, Angamaly, Kerala – 683577)</h4>
                </div>
            `;
        }
    }
"""
content = content.replace("    function printModalDoc() {", update_preview_js + "\n    function printModalDoc() {")

# 3. Add Excel download button to Document Repository
old_doc_repo_actions = """                                <button type="button" class="btn-action" style="background-color: var(--primary); color: white;" onclick="editDocument('{{ doc.id }}', '{{ doc.name|escapejs }}', '{{ doc.category.id|default:'' }}', '{{ doc.content_json|escapejs }}')">
                                    Edit
                                </button>
                                {% endif %}
                                <a href="{% url 'delete_document' doc.id %}" onclick="return confirm('Are you sure you want to delete this document?')" class="btn-action btn-action-delete">"""

new_doc_repo_actions = """                                <button type="button" class="btn-action" style="background-color: var(--primary); color: white;" onclick="editDocument('{{ doc.id }}', '{{ doc.name|escapejs }}', '{{ doc.category.id|default:'' }}', '{{ doc.content_json|escapejs }}')">
                                    Edit
                                </button>
                                <button type="button" class="btn-action" style="background-color: var(--success); color: white;" onclick="showDownloadModal('custom_doc', '{{ doc.id }}')">
                                    📥 Excel
                                </button>
                                {% endif %}
                                <a href="{% url 'delete_document' doc.id %}" onclick="return confirm('Are you sure you want to delete this document?')" class="btn-action btn-action-delete">"""
content = content.replace(old_doc_repo_actions, new_doc_repo_actions)

# 4. Modify showDownloadModal to support Custom Docs
old_download_js = """<script>
function showDownloadModal(type) {
    document.getElementById('dl_type').value = type;
    document.getElementById('downloadModal').style.display = 'flex';
}
function triggerDownload() {
    var heading = document.getElementById('dl_heading').value;
    var orientation = document.getElementById('dl_orientation').value;
    var dlType = document.getElementById('dl_type').value;
    
    var url = (dlType === 'combined') ? "{% url 'Lab Download Combined' %}" : "{% url 'Lab Download' %}";
    window.location.href = url + "?heading=" + heading + "&orientation=" + orientation;
    document.getElementById('downloadModal').style.display = 'none';
}
</script>"""

new_download_js = """<script>
function showDownloadModal(type, docId = null) {
    document.getElementById('dl_type').value = type;
    document.getElementById('dl_doc_id').value = docId || '';
    
    // Hide download type selector if it's a specific custom doc
    if (type === 'custom_doc') {
        document.getElementById('dl_type_container').style.display = 'none';
    } else {
        document.getElementById('dl_type_container').style.display = 'block';
    }
    
    document.getElementById('downloadModal').style.display = 'flex';
}
function triggerDownload() {
    var heading = document.getElementById('dl_heading').value;
    var orientation = document.getElementById('dl_orientation').value;
    var dlType = document.getElementById('dl_type').value;
    var docId = document.getElementById('dl_doc_id').value;
    
    var url = "";
    if (dlType === 'custom_doc' && docId) {
        url = "/download-custom-doc-excel/" + docId + "/";
    } else if (dlType === 'combined') {
        url = "{% url 'Lab Download Combined' %}";
    } else {
        url = "{% url 'Lab Download' %}";
    }
    
    window.location.href = url + "?heading=" + heading + "&orientation=" + orientation;
    document.getElementById('downloadModal').style.display = 'none';
}
</script>"""
content = content.replace(old_download_js, new_download_js)

# Add dl_doc_id and dl_type_container to HTML modal
old_dl_type = """            <div style="margin-bottom: 15px;">
                <label style="font-weight:bold; display:block; margin-bottom:5px;">Download Type:</label>
                <select id="dl_type" class="form-input" style="width:100%;">
                    <option value="single">Single Labs (Excel)</option>
                    <option value="combined">Combined Labs (Excel)</option>
                </select>
            </div>"""
            
new_dl_type = """            <div id="dl_type_container" style="margin-bottom: 15px;">
                <label style="font-weight:bold; display:block; margin-bottom:5px;">Download Type:</label>
                <select id="dl_type" class="form-input" style="width:100%;">
                    <option value="single">Single Labs (Excel)</option>
                    <option value="combined">Combined Labs (Excel)</option>
                    <option value="custom_doc" style="display:none;">Custom Document</option>
                </select>
            </div>
            <input type="hidden" id="dl_doc_id" value="">"""
content = content.replace(old_dl_type, new_dl_type)


with open("templates/dashboard.html", "w") as f:
    f.write(content)

print("Updated dashboard.html successfully")
