import sys

with open('templates/auto_lab_allotment.html', 'r') as f:
    content = f.read()

# 1. Update the renderParallelForCurrentBatch call inside change listener
old_render_parallel = '''            pSub2Select.insertAdjacentHTML('beforeend', `<option value="CH">CH</option>`);
            pSub2Select.insertAdjacentHTML('beforeend', `<option value="PHY">PHY</option>`);
            renderParallelForCurrentBatch(batchId);'''

new_render_parallel = '''            pSub2Select.insertAdjacentHTML('beforeend', `<option value="CH">CH</option>`);
            pSub2Select.insertAdjacentHTML('beforeend', `<option value="PHY">PHY</option>`);
            renderParallelForCurrentBatch();'''

content = content.replace(old_render_parallel, new_render_parallel)

# 2. Update addParallelBtn and renderParallelForCurrentBatch and removeParallel
old_parallel_logic = '''        // Add Parallel Group
        document.getElementById('addParallelBtn').addEventListener('click', () => {
            const bId = parseInt(mainBatchSelect.value);
            const sub1 = pSub1Select.value;
            const sub2 = pSub2Select.value;
            if(bId && sub1 && sub2 && sub1 !== sub2) {
                const bName = mainBatchSelect.options[mainBatchSelect.selectedIndex].text;
                parallelGroups.push({batch_id: bId, batch_name: bName, sub1, sub2});
                renderParallelForCurrentBatch(bId);
            }
        });

        function renderParallelForCurrentBatch(batchId) {
            currentParallelGroupList.innerHTML = '';
            parallelGroups.forEach((pg, idx) => {
                if (pg.batch_id === batchId) {
                    let li = document.createElement('li');
                    li.className = "flex justify-between items-center bg-gray-100 dark:bg-gray-600 p-2 rounded";
                    li.innerHTML = `
                        <span>${pg.sub1} || ${pg.sub2}</span>
                        <button class="text-red-500 hover:text-red-700 font-bold ml-2" onclick="removeParallel(${idx}, ${batchId})">×</button>
                    `;
                    currentParallelGroupList.appendChild(li);
                }
            });
        }
        window.removeParallel = (idx, batchId) => { 
            parallelGroups.splice(idx, 1); 
            saveState();
            renderParallelForCurrentBatch(batchId); 
        };'''

new_parallel_logic = '''        // Add Parallel Group
        document.getElementById('addParallelBtn').addEventListener('click', () => {
            const selectedOptions = Array.from(mainBatchSelect.selectedOptions);
            const sub1 = pSub1Select.value;
            const sub2 = pSub2Select.value;
            if(selectedOptions.length > 0 && sub1 && sub2 && sub1 !== sub2) {
                selectedOptions.forEach(opt => {
                    const bId = parseInt(opt.value);
                    const bName = opt.text;
                    const exists = parallelGroups.some(p => p.batch_id === bId && p.sub1 === sub1 && p.sub2 === sub2);
                    if (!exists) {
                        parallelGroups.push({batch_id: bId, batch_name: bName, sub1, sub2});
                    }
                });
                renderParallelForCurrentBatch();
            }
        });

        function renderParallelForCurrentBatch() {
            currentParallelGroupList.innerHTML = '';
            const selectedIds = Array.from(mainBatchSelect.selectedOptions).map(o => parseInt(o.value));
            const uniqueGroups = [];
            parallelGroups.forEach(pg => {
                if (selectedIds.includes(pg.batch_id)) {
                    if (!uniqueGroups.some(u => u.sub1 === pg.sub1 && u.sub2 === pg.sub2)) {
                        uniqueGroups.push(pg);
                    }
                }
            });
            uniqueGroups.forEach(pg => {
                let li = document.createElement('li');
                li.className = "flex justify-between items-center bg-gray-100 dark:bg-gray-600 p-2 rounded";
                li.innerHTML = `
                    <span>${pg.sub1} || ${pg.sub2}</span>
                    <button class="text-red-500 hover:text-red-700 font-bold ml-2" onclick="removeParallel('${pg.sub1}', '${pg.sub2}')">×</button>
                `;
                currentParallelGroupList.appendChild(li);
            });
        }
        window.removeParallel = (sub1, sub2) => { 
            const selectedIds = Array.from(mainBatchSelect.selectedOptions).map(o => parseInt(o.value));
            parallelGroups = parallelGroups.filter(p => !(selectedIds.includes(p.batch_id) && p.sub1 === sub1 && p.sub2 === sub2));
            saveState();
            renderParallelForCurrentBatch(); 
        };'''

content = content.replace(old_parallel_logic, new_parallel_logic)

with open('templates/auto_lab_allotment.html', 'w') as f:
    f.write(content)
