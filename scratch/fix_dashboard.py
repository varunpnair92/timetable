with open("templates/dashboard.html", "r") as f:
    content = f.read()

bad_insertion_start = "<!-- Download Options Modal -->"
bad_insertion_end = "</script>\n\n</body>\n            </html>\n        `);\n        frameDoc.close();"
# Wait, let's just find the first `<!-- Download Options Modal -->` and replace everything up to the `</body>\n            </html>` with just `</body>\n            </html>`

# Let's find the exact text
start_idx = content.find(bad_insertion_start)
if start_idx != -1:
    end_idx = content.find("</body>\n            </html>", start_idx)
    if end_idx != -1:
        # We replace the text from start_idx to end_idx with "</body>\n            </html>"
        # Wait, the first occurrence is indeed the bad one inside the script. 
        # But let's make sure it's the one before `frameDoc.close()`
        
        # Check if the next one is at the end of the file
        content = content[:start_idx] + "</body>\n            </html>" + content[end_idx + len("</body>\n            </html>"):]

with open("templates/dashboard.html", "w") as f:
    f.write(content)

print("Fixed dashboard.html")
