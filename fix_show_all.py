import sys

with open('templates/auto_lab_allotment.html', 'r') as f:
    content = f.read()

# 1. Update the change event listener
old_change = '''            if (selectedOptions.length > 1) {
                parallelSubjectDiv.classList.add('hidden'); // Parallel subjects too complex for multi-select
                labPriorityDiv.classList.add('hidden');
            } else {
                parallelSubjectDiv.classList.remove('hidden');
                labPriorityDiv.classList.remove('hidden');
            }'''

new_change = '''            parallelSubjectDiv.classList.remove('hidden');
            labPriorityDiv.classList.remove('hidden');'''

content = content.replace(old_change, new_change)

with open('templates/auto_lab_allotment.html', 'w') as f:
    f.write(content)
