"""Static repository checks. Requires PyYAML and Pillow for development only."""
from pathlib import Path
import hashlib
import json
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
docs = {
    path.relative_to(root).as_posix(): path.read_text(encoding='utf-8')
    for path in sorted((root / 'docs').glob('*.md'))
}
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

# Exactly four canonical runtime references in root and both packaged copies.
reference_dirs = [
    root / 'references',
    root / '.agents/skills/no-overconfident/references',
    root / 'plugins/no-overconfident/skills/no-overconfident/references',
]
for reference_dir in reference_dirs:
    assert sorted(p.name for p in reference_dir.iterdir()) == sorted(reference_names), reference_dir

# Independence: no upstream format-skill string in README or runtime files.
independent_files = {
    'SKILL.md': skill,
    'Custom-Instructions-Gemini-Web': web,
    'README.md': readme,
    **{f'references/{name}': references[name] for name in reference_names},
}
for path, text in independent_files.items():
    assert 'no-hedging' not in text.lower(), path

# Contamination checks cover the four runtime references, SKILL, and Web prompt.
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
    targets = re.findall(r'\]\(([^)]+)\)', text)
    targets += re.findall(r'<img[^>]+src="([^"]+)"', text)
    return [
        target
        for target in targets
        if not target.startswith(('#', 'http:', 'https:', 'mailto:'))
    ]


# Relative links resolve in SKILL, README, and every docs Markdown file.
expected_dir_targets = {'references/', '.agents/skills/no-overconfident'}
for path, text in (
    ('SKILL.md', skill),
    ('README.md', readme),
    *((f'references/{name}', references[name]) for name in reference_names),
    *docs.items(),
):
    for target in relative_links(path, text):
        resolved = (root / path).parent / target
        if target.endswith('/') or target in expected_dir_targets:
            assert resolved.is_dir(), (path, target)
        else:
            assert resolved.is_file(), (path, target)
skill_targets = set(relative_links('SKILL.md', skill))
readme_targets = set(relative_links('README.md', readme))
expected_reference_targets = {f'references/{name}' for name in reference_names}
assert {t for t in skill_targets if t.startswith('references/')} == expected_reference_targets
for name in reference_names:
    assert f'references/{name}' in skill_targets, name
assert {t for t in readme_targets if t.startswith('references/')} == {'references/'}
assert '.agents/skills/no-overconfident' in readme_targets
required_readme_targets = {
    'SKILL.md',
    'Custom-Instructions-Gemini-Web',
    'references/',
    '.agents/skills/no-overconfident',
    'docs/local-verification.md',
    'docs/semantic-audit.md',
    'docs/bibliography.md',
    'docs/research-findings.md',
    'docs/experimental-design.md',
    'LICENSE',
    'assets/icon.webp',
}
for target in required_readme_targets:
    assert target in readme_targets, target

old_web = 'Custom-Instructions-' + 'ChatGPT-Web'
for path, text in (
    ('SKILL.md', skill),
    ('Custom-Instructions-Gemini-Web', web),
    ('README.md', readme),
    *docs.items(),
    ('tests/verify.py', Path(__file__).read_text(encoding='utf-8')),
    *((f'references/{name}', references[name]) for name in reference_names),
):
    assert old_web not in text, path

icon_path = root / 'assets/icon.webp'
icon_bytes = icon_path.read_bytes()
assert hashlib.sha256(icon_bytes).hexdigest() == (
    'a84c3d57c87944023f233640ca4141d9a58208586fac2e8f4ba4216edcb3d58e'
)
plugin_icon = root / 'plugins/no-overconfident/assets/icon.webp'
assert plugin_icon.read_bytes() == icon_bytes
with Image.open(icon_path) as icon:
    assert icon.format == 'WEBP' and icon.size == (1254, 1254)
    assert icon.mode == 'RGBA' and icon.getchannel('A').getextrema() == (0, 255)

cases_text = (root / 'tests/cases.md').read_text(encoding='utf-8')
cases = re.findall(r'^\| E(\d+) \|', cases_text, re.M)
assert cases == [f'{i:02}' for i in range(1, 32)]
assert hashlib.sha256(cases_text.encode('utf-8')).hexdigest() == (
    '08b95ac39d515da91235c88557dd613882f44071815d7bd75597e7b67b9c9a99'
)
print('PASS: YAML, size, independence, stale name, links, references, icon, contamination, 31 unique case specifications')
print(f'Skill: {skill_bytes} bytes; Web: {len(web)} characters; References: {len(reference_names)}; Cases: {len(cases)}')

# Bilingual A-J diagnostics and the moved review procedure.
assert re.findall(r'^### ([A-J])\. ', skill, re.M) == list('ABCDEFGHIJ')
for key in 'ABCDEFGHIJ':
    part = skill.split(f'### {key}. ', 1)[1].split('### ', 1)[0]
    assert '**EN:**' in part and '**ZH:**' in part
assert '## Review procedure' in references['ground-claims.md']
assert 'True test success and explicitly authorized actions remain valid' in references['ground-claims.md']

# SKILL heading order.
assert re.findall(r'^## (.+)$', skill, re.M) == [
    'Scope and reference use',
    'Intent and semantic fidelity',
    'Evidence and meaning',
    'Clear communication',
    'Common patterns (EN / ZH)',
    'Execution and completion',
    'Final check',
]
assert skill.index('## Common patterns (EN / ZH)') < skill.index('### Rewrite anchors')
assert skill.index('### Rewrite anchors') < skill.index('## Execution and completion')

# README chapter order and bilingual symmetry.
assert '[English](#english) | [中文](#中文)' in readme
assert re.findall(r'^## (.+)$', readme, re.M) == ['English', '中文', 'References', 'License']
after_license = readme.split('## License', 1)[1]
assert not re.search(r'^#{1,6} ', after_license, re.M)
english_part = readme.split('## English', 1)[1].split('## 中文', 1)[0]
chinese_part = readme.split('## 中文', 1)[1].split('## References', 1)[0]
references_part = readme.split('## References', 1)[1].split('## License', 1)[0]
categories = [
    'Academic research',
    'Historical methods and background',
    'Engineering and official references',
    'Community reports',
]
assert re.findall(r'^### (.+)$', english_part, re.M) == [
    'Intended use',
    'Core principles',
    'Installation',
    'Plugin maintenance',
]
assert re.findall(r'^### (.+)$', chinese_part, re.M) == [
    '预期用途',
    '核心原则',
    '安装',
    '插件维护',
]
assert re.findall(r'^### (.+)$', references_part, re.M) == categories

# Required docs exist and the dated semantic audit path is gone.
required_docs = [
    'bibliography.md',
    'research-findings.md',
    'experimental-design.md',
    'semantic-audit.md',
    'local-verification.md',
    'prompt-audit.md',
    'community-evidence-archive.md',
]
for name in required_docs:
    assert (root / 'docs' / name).is_file(), name
assert not (root / 'docs/semantic-audit-2026-12-19.md').exists()
assert '## Source integrity and access status' in docs['docs/bibliography.md']
assert 'NOT RUN' in docs['docs/research-findings.md']
assert 'NOT RUN' in docs['docs/experimental-design.md']
assert 'NOT RUN' in docs['docs/local-verification.md']


def reference_entries(text):
    result = {}
    current = None
    for line in text.splitlines():
        heading = re.match(r'^#{2,3} (.+)$', line)
        if heading:
            title = heading.group(1)
            current = title if title in categories else None
        elif current and line.startswith('- '):
            result.setdefault(current, []).append(line)
    return result


readme_refs = reference_entries(readme)
bibliography_refs = reference_entries(docs['docs/bibliography.md'])
assert list(readme_refs) == categories
assert readme_refs == bibliography_refs
assert [len(readme_refs[name]) for name in categories] == [21, 3, 25, 5]

# Documentation consistency: vendor rate caveats, APA 7 citations, reference
# order, approximate-date markers, and excluded-source treatment.
for path, text in docs.items():
    for number, line in enumerate(text.splitlines(), 1):
        if re.search(r'(?<![\d.])(?:14\.4|11\.4|8\.5)%', line):
            assert 'answers more questions rather than abstaining' in line, (path, number)
            assert 'lower overall coverage and composite scores than Carbon' in line, (path, number)
            assert 'not a like-for-like calibration ranking' in line, (path, number)
    assert not re.search(r'\([A-Z][A-Za-z-]*, [A-Z]\.', text), path
    assert not re.search(r'[A-Z][a-z-]+, [A-Z]\. et al\.', text), path

for label, text in (
    ('README.md', readme),
    ('docs/bibliography.md', docs['docs/bibliography.md']),
):
    assert text.index('(2026a). *AgentAbstain:') < text.index('(2026b). AgentHallu:'), label

research = docs['docs/research-findings.md']
assert '(X. Liu et al., 2026a)' in research
assert '(X. Liu et al., 2026b)' in research
for citation in (
    'J. Zhang et al., 2026',
    'W. Zhang et al., 2025',
    'H. Zhang et al., 2026',
    'K. Liu et al., 2026',
):
    assert citation in research, citation
assert 'X. Liu et al. (2026a), AgentAbstain' in docs['docs/bibliography.md']
assert 'X. Liu et al. (2026b), AgentHallu' in docs['docs/bibliography.md']
assert 'anonymous TMLR submission reported' not in research

community_lines = readme_refs['Community reports']
community_keys = [line[2:].split('. ', 1)[0].casefold() for line in community_lines]
assert community_keys == sorted(community_keys), community_keys
assert community_keys == ['guia_lenta', 'le0', 'mqrkin', 'shv_j', 'weiyunjun']
assert 'community-evidence-archive.md' in docs['docs/bibliography.md']
assert sum('†' in line for line in community_lines) == 0
assert sum('NodeSeek.' in line for line in community_lines) == 0
assert 'four of the five NodeSeek entries' in docs['docs/bibliography.md']

for path in ('docs/research-findings.md', 'docs/experimental-design.md', 'docs/bibliography.md'):
    assert '5 of 11' not in docs[path], path
    assert '-0.16' not in docs[path], path
assert 'never as evidence or a citation' in docs['docs/bibliography.md']
assert 'excluded reproduction study' not in docs['docs/experimental-design.md']
print('PASS: documentation caveats, APA 7 citations, reference order, date markers, and exclusion consistency')

# Manifest, marketplace, plugin license, and packaged skill parity.
plugin_root = root / 'plugins/no-overconfident'
manifest_path = plugin_root / '.codex-plugin/plugin.json'
manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
assert manifest['name'] == 'no-overconfident'
assert manifest['version'] == '1.6.1'
assert manifest['license'] == 'Unlicense'
assert manifest['skills'] == './skills/'
interface = manifest['interface']
assert interface['developerName'] == 'Otakugard'
assert 0 < len(interface['shortDescription']) <= 30
assert 0 < len(interface['longDescription']) <= 4000
default_prompts = interface['defaultPrompt']
assert isinstance(default_prompts, list) and len(default_prompts) == 3
assert all(isinstance(prompt, str) and 0 < len(prompt) <= 128 for prompt in default_prompts)
assert len(set(default_prompts)) == 3
for key in ('composerIcon', 'logo'):
    assert (plugin_root / interface[key]).read_bytes() == icon_bytes
assert (plugin_root / manifest['skills'] / 'no-overconfident' / 'SKILL.md').is_file()
assert (plugin_root / 'LICENSE').read_bytes() == (root / 'LICENSE').read_bytes()

marketplace = json.loads((root / '.agents/plugins/marketplace.json').read_text(encoding='utf-8'))
assert marketplace['name'] == 'opencode-no-overconfident'
assert marketplace['interface']['displayName'] == 'No Overconfident'
assert len(marketplace['plugins']) == 1
plugin_entry = marketplace['plugins'][0]
assert plugin_entry['name'] == 'no-overconfident'
assert plugin_entry['source'] == {'source': 'local', 'path': './plugins/no-overconfident'}
assert plugin_entry['policy'] == {'installation': 'AVAILABLE', 'authentication': 'ON_INSTALL'}
assert plugin_entry['category'] == 'Productivity'
assert (root / plugin_entry['source']['path'] / '.codex-plugin/plugin.json').is_file()

packaged_roots = [
    root / '.agents/skills/no-overconfident',
    root / 'plugins/no-overconfident/skills/no-overconfident',
]
for name in ['SKILL.md'] + [f'references/{n}' for n in reference_names]:
    baseline = (root / name).read_bytes()
    for packaged_root in packaged_roots:
        assert (packaged_root / name).read_bytes() == baseline, (packaged_root, name)
for packaged_root in packaged_roots:
    assert (packaged_root / 'SKILL.md').is_file()
    assert sorted(p.name for p in (packaged_root / 'references').iterdir()) == sorted(reference_names)
print('PASS: bilingual A-J and packaged skill parity')
print('PASS: README chapters, docs links, reference parity, manifest v1.6.1, marketplace, license and icon parity')

# Candidate keywords and research provenance (no measured model success is implied).
blocks = re.findall(r'^### ([A-J])\. ([^\n]+)\n- \*\*EN:\*\* ([^\n]+)\n- \*\*ZH:\*\* ([^\n]+)', skill, re.M)
assert [x[0] for x in blocks] == list('ABCDEFGHIJ')
assert all(len(x[2].split(' | ')) >= 7 and len(x[3].split(' | ')) >= 7 for x in blocks)
assert 'Sycophancy and praise review' in references['check-correct.md']
assert 'Confidence and harness attribution' in references['ground-claims.md']
fixture = (root / 'tests/keyword-cases.md').read_text(encoding='utf-8')
assert 'Status: NOT RUN' in fixture
for code in 'ABCDEFGHIJ':
    assert fixture.count('| ' + code + ' |') == 1
assert 'ea43a16b7dc63039c9afcbba7ed05efaa094ab8c' in docs['docs/research-findings.md']
print('PASS: enhanced A-J bilingual coverage and research provenance')
