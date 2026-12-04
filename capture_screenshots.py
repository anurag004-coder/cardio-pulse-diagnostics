import subprocess
import os

edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Simulator screenshot (active by default)
out_sim = r'D:\minor_project_heart_disease\outputs\frontend_simulator.png'
cmd_sim = [
    edge_path, '--headless', '--disable-gpu', '--hide-scrollbars',
    '--window-size=1280,1050', '--screenshot=' + out_sim,
    'file:///' + os.path.abspath('index.html').replace(os.sep, '/')
]
subprocess.run(cmd_sim, timeout=15)
print('Simulator screenshot exists:', os.path.exists(out_sim))

# 2. Baseline tab active
html_base = html.replace('id="tab-sim" class="tab-content-panel active"', 'id="tab-sim" class="tab-content-panel"')
html_base = html_base.replace('id="tab-baseline" class="tab-content-panel"', 'id="tab-baseline" class="tab-content-panel active"')
html_base = html_base.replace('id="tab-btn-sim" class="tab-btn active"', 'id="tab-btn-sim" class="tab-btn"')
html_base = html_base.replace('id="tab-btn-baseline" class="tab-btn"', 'id="tab-btn-baseline" class="tab-btn active"')

with open('temp_base.html', 'w', encoding='utf-8') as f:
    f.write(html_base)

out_base = r'D:\minor_project_heart_disease\outputs\frontend_pca_benchmark.png'
cmd_base = [
    edge_path, '--headless', '--disable-gpu', '--hide-scrollbars',
    '--window-size=1280,1100', '--screenshot=' + out_base,
    'file:///' + os.path.abspath('temp_base.html').replace(os.sep, '/')
]
subprocess.run(cmd_base, timeout=15)
if os.path.exists('temp_base.html'):
    os.remove('temp_base.html')
print('PCA Benchmark screenshot exists:', os.path.exists(out_base))

# 3. Matrix tab active
html_mat = html.replace('id="tab-sim" class="tab-content-panel active"', 'id="tab-sim" class="tab-content-panel"')
html_mat = html_mat.replace('id="tab-matrix" class="tab-content-panel"', 'id="tab-matrix" class="tab-content-panel active"')
html_mat = html_mat.replace('id="tab-btn-sim" class="tab-btn active"', 'id="tab-btn-sim" class="tab-btn"')
html_mat = html_mat.replace('id="tab-btn-matrix" class="tab-btn"', 'id="tab-btn-matrix" class="tab-btn active"')

with open('temp_mat.html', 'w', encoding='utf-8') as f:
    f.write(html_mat)

out_mat = r'D:\minor_project_heart_disease\outputs\frontend_matrix.png'
cmd_mat = [
    edge_path, '--headless', '--disable-gpu', '--hide-scrollbars',
    '--window-size=1280,1100', '--screenshot=' + out_mat,
    'file:///' + os.path.abspath('temp_mat.html').replace(os.sep, '/')
]
subprocess.run(cmd_mat, timeout=15)
if os.path.exists('temp_mat.html'):
    os.remove('temp_mat.html')
print('Matrix screenshot exists:', os.path.exists(out_mat))
