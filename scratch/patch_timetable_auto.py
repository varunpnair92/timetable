with open("templates/timetable_auto.html", "r") as f:
    content = f.read()

download_modal_html = """
<!-- Download Options Modal -->
<div id="downloadModal" style="display:none; position:fixed; top:30%; left:50%; transform:translate(-50%, -50%); background:white; padding:25px; border:1px solid #ccc; z-index:10000; width:350px; text-align:left; border-radius:8px; box-shadow: 0 4px 15px rgba(0,0,0,0.2);">
    <h3 style="margin-top:0;">Download Options</h3>
    <div style="margin-bottom: 15px;">
        <label style="font-weight:bold; display:block; margin-bottom:5px;">Heading Style:</label>
        <select id="dl_heading" style="width:100%; padding:6px; border-radius:4px; border:1px solid #ccc;">
            <option value="new">New Heading</option>
            <option value="old">Old Heading</option>
        </select>
    </div>
    <div style="margin-bottom: 20px;">
        <label style="font-weight:bold; display:block; margin-bottom:5px;">Paper Orientation:</label>
        <select id="dl_orientation" style="width:100%; padding:6px; border-radius:4px; border:1px solid #ccc;">
            <option value="landscape">Landscape</option>
            <option value="portrait">Portrait</option>
        </select>
    </div>
    <div style="margin-bottom: 15px;">
        <label style="font-weight:bold; display:block; margin-bottom:5px;">Download Type:</label>
        <select id="dl_type" style="width:100%; padding:6px; border-radius:4px; border:1px solid #ccc;">
            <option value="single">Single Labs (Excel)</option>
            <option value="combined">Combined Labs (Excel)</option>
        </select>
    </div>
    <div style="text-align:right;">
        <button onclick="document.getElementById('downloadModal').style.display='none'" style="padding:8px 12px; margin-right:10px; cursor:pointer;">Cancel</button>
        <button onclick="triggerDownload()" style="background:#007bff; color:white; border:none; padding:8px 15px; border-radius:4px; font-weight:bold; cursor:pointer;">Download</button>
    </div>
</div>
<script>
function showDownloadModal() {
    document.getElementById('downloadModal').style.display = 'block';
}
function triggerDownload() {
    var heading = document.getElementById('dl_heading').value;
    var orientation = document.getElementById('dl_orientation').value;
    var dlType = document.getElementById('dl_type').value;
    
    var url = (dlType === 'combined') ? "{% url 'Lab Download Combined' %}" : "{% url 'Lab Download' %}";
    window.location.href = url + "?heading=" + heading + "&orientation=" + orientation;
    document.getElementById('downloadModal').style.display = 'none';
}
</script>
"""

content = content.replace(
    '<div style="background: #e9ecef; padding: 10px; border-radius: 5px;">',
    '<div style="background: #e9ecef; padding: 10px; border-radius: 5px; display: flex; gap: 15px; align-items: center;">'
)

if "📥 Download Excel" not in content:
    content = content.replace(
        '</form>\n        </div>',
        '</form>\n            <button onclick="showDownloadModal()" style="background-color: #28a745; color: white; border: none; padding: 6px 12px; border-radius: 4px; font-weight: bold; cursor: pointer;">📥 Download Excel</button>\n        </div>'
    )
    
    content = content.replace("</body>", download_modal_html + "\n</body>")

with open("templates/timetable_auto.html", "w") as f:
    f.write(content)

print("Patch applied to timetable_auto.html")
