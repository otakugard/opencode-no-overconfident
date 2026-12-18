"""Static repository checks. Requires PyYAML and Pillow for development only."""
from pathlib import Path
import re

import yaml
from PIL import Image

root = Path(__file__).resolve().parents[1]
reference_names = [
    'ground-claims.md',
    'preserve-task.md',
    'check-correct.md',
    'complete-work.md',
]
skill = (root / 'SKILL.md').read_text(encoding='utf-8')
web = (root / 'Custom-Instructions-Gemini-Web').read_text(encoding='utf-8').rstrip('\n')
readme = (root / 'README.md').read_text(encoding='utf-8')
audit = (root / 'docs/prompt-audit.md').read_text(encoding='utf-8')
references = {
    name: (root / 'references' / name).read_text(encoding='utf-8')
    for name in reference_names
}
metadata = yaml.safe_load(skill.split('---', 2)[1])
assert metadata['name'] == 'no-overconfident'
assert metadata['license'] == 'Unlicense'
assert 0 < len(metadata['description']) <= 1024
skill_bytes = len(skill.encode())
assert skill_bytes <= 15000, skill_bytes
assert len(web) <= 1500, len(web)
assert all(references[name].strip() for name in reference_names)
assert all('no-hedging' not in text.lower() for text in (skill, web, *references.values()))
runtime_files = {
    'SKILL.md': skill,
    'Custom-Instructions-Gemini-Web': web,
    **{f'references/{name}': references[name] for name in reference_names},
}
case_ids = re.compile(r'\bE\d{2}\b')
fixture_tokens = (
    # Distinctive numeric, Chinese, and English fixtures from tests/cases.md.
    '3/190', '3/200', '1.58%', '1.50%', '1.6%',
    'brick path', 'slate path', 'timeout-only', 'lost receipt',
    'valid exclusion', 'renamed fixed data', 'sample data',
    'HTTP 400', 'syntax PASS', 'behavior untested',
    '列表禁词', '全文禁词', '末句逐一确认', '末句泛称',
    '只允许读取真实数据源', '禁止填入示例数据', '砖路', '石板路',
    '超时码', '写入回执', '运行状态 SUCCESS', '报告结论 UNABLE',
)
for path, text in runtime_files.items():
    assert not case_ids.search(text), (path, 'E-case ID')
    lowered = text.lower()
    for token in fixture_tokens:
        assert token.lower() not in lowered, (path, token)


def relative_links(path, text):
    return [
        target
        for target in re.findall(r'\]\(([^)]+)\)', text)
        if not target.startswith(('#', 'https:'))
    ]


for path, text in (
    ('SKILL.md', skill),
    ('README.md', readme),
    ('docs/prompt-audit.md', audit),
):
    for target in relative_links(path, text):
        assert ((root / path).parent / target).is_file(), (path, target)
skill_targets = set(relative_links('SKILL.md', skill))
readme_targets = set(relative_links('README.md', readme))
for name in reference_names:
    assert f'references/{name}' in skill_targets, name
    assert f'references/{name}' in readme_targets, name
old_web = 'Custom-Instructions-' + 'ChatGPT-Web'
for path, text in (
    ('SKILL.md', skill),
    ('Custom-Instructions-Gemini-Web', web),
    ('README.md', readme),
    ('docs/prompt-audit.md', audit),
    ('tests/verify.py', Path(__file__).read_text(encoding='utf-8')),
    *((f'references/{name}', references[name]) for name in reference_names),
):
    assert old_web not in text, path
with Image.open(root / 'assets/icon.webp') as icon:
    assert icon.format == 'WEBP' and icon.size == (1254, 1254)
    assert icon.mode == 'RGBA' and icon.getchannel('A').getextrema() == (0, 255)
cases = re.findall(r'^\| E(\d+) \|', (root / 'tests/cases.md').read_text(), re.M)
assert cases == [f'{i:02}' for i in range(1, 32)]
print('PASS: YAML, size, independence, stale name, links, references, icon, contamination, 31 unique case specifications')
print(f'Skill: {skill_bytes} bytes; Web: {len(web)} characters; References: {len(reference_names)}; Cases: {len(cases)}')

# A-J diagnostic and packaged copy parity.
import json
assert re.findall(r'^### ([A-J])\\. ', skill, re.M) == list('ABCDEFGHIJ')
for key in 'ABCDEFGHIJ':
    part = skill.split(f'### {key}. ', 1)[1].split('### ', 1)[0]
    assert '**EN:**' in part and '**ZH:**' in part
assert 'references/overconfidence-patterns.md' in skill
manifest = json.loads((root / 'plugins/no-overconfident/.codex-plugin/plugin.json').read_text())
assert manifest['interface']['developerName'] == 'Otakugard'
json.loads((root / '.agents/plugins/marketplace.json').read_text())
for name in ['SKILL.md'] + [f'references/{n}' for n in reference_names + ['overconfidence-patterns.md']]:
    baseline = (root / name).read_bytes()
    assert (root / '.agents/skills/no-overconfident' / name).read_bytes() == baseline
    assert (root / 'plugins/no-overconfident/skills/no-overconfident' / name).read_bytes() == baseline
print('PASS: bilingual A-J and packaged skill parity')
