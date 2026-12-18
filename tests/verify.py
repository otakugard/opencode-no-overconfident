"""Static repository checks. Requires PyYAML and Pillow for development only."""
from pathlib import Path
import re

import yaml
from PIL import Image

root = Path(__file__).resolve().parents[1]
skill = (root / 'SKILL.md').read_text(encoding='utf-8')
web = (root / 'Custom-Instructions-ChatGPT-Web').read_text(encoding='utf-8').rstrip('\n')
readme = (root / 'README.md').read_text(encoding='utf-8')
metadata = yaml.safe_load(skill.split('---', 2)[1])
assert metadata['name'] == 'no-overconfident'
assert metadata['license'] == 'Unlicense'
assert 0 < len(metadata['description']) <= 1024
assert len(skill.encode()) <= 3500 and len(web) <= 1500
assert all('no-hedging' not in text.lower() for text in (skill, web, readme))
for target in re.findall(r'\]\(([^)]+)\)', readme):
    if not target.startswith(('#', 'https:')):
        assert (root / target).is_file(), target
with Image.open(root / 'assets/icon.webp') as icon:
    assert icon.format == 'WEBP' and icon.size == (1254, 1254)
    assert icon.mode == 'RGBA' and icon.getchannel('A').getextrema() == (0, 255)
cases = re.findall(r'^\| E(\d+) \|', (root / 'tests/cases.md').read_text(), re.M)
assert cases == [f'{i:02}' for i in range(1, 21)]
print('PASS: YAML, size, independence, README links, icon, 20 unique case specifications')
print(f'Skill: {len(skill.encode())} bytes; Web: {len(web)} characters')
