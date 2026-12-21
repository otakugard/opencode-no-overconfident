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

# Independence: no external skill string in README or runtime files.
independent_files = {
    'SKILL.md': skill,
    'Custom-Instructions-Gemini-Web': web,
    'README.md': readme,
    **{f'references/{name}': references[name] for name in reference_names},
}
external_skill_tokens = (
    'no-hedging',
    'agent-prompt-refactoring',
    'scientific-debugging',
    'humanizer',
    'lieflat',
    'ponytail',
)
for path, text in independent_files.items():
    lowered = text.lower()
    for token in external_skill_tokens:
        assert token not in lowered, (path, token)

# Contamination checks cover the four runtime references, SKILL, and Web prompt.
runtime_files = {
    'SKILL.md': skill,
    'Custom-Instructions-Gemini-Web': web,
    **{f'references/{name}': references[name] for name in reference_names},
}
case_ids = re.compile(r'\bE\d{2}\b')
kw_case_ids = re.compile(r'\bKW-[A-Z0-9-]+\b')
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
    assert not kw_case_ids.search(text), (path, 'KW-case ID')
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
assert [len(readme_refs[name]) for name in categories] == [27, 3, 25, 5]
assert 'Private repository access' not in readme
assert '私有仓库' not in readme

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
assert manifest['version'] == '1.8.0'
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
print('PASS: README chapters, docs links, reference parity, manifest v1.8.0, marketplace, license and icon parity')

# Candidate keywords, compound patterns, and research provenance (no measured model success is implied).
blocks = re.findall(
    r'^### ([A-J])\. ([^\n]+)\n- \*\*EN:\*\* ([^\n]+)\n- \*\*ZH:\*\* ([^\n]+)\n- \*\*Review:\*\* ([^\n]+)',
    skill,
    re.M,
)
assert [x[0] for x in blocks] == list('ABCDEFGHIJ')
seen_en = {}
seen_zh = {}
parsed_vocab = {}
for code, _title, en_line, zh_line, review_line in blocks:
    en_items = [item.strip().strip('`') for item in en_line.split(' | ')]
    zh_items = [item.strip().strip('`') for item in zh_line.split(' | ')]
    assert len(en_items) >= 10 and len(zh_items) >= 10, (code, len(en_items), len(zh_items))
    assert len(en_items) == len(zh_items), (code, len(en_items), len(zh_items))
    assert review_line.strip(), code
    for item in en_items:
        key = item.lower()
        assert key not in seen_en, ('duplicate EN cue', code, seen_en[key], item)
        seen_en[key] = code
    for item in zh_items:
        assert item not in seen_zh, ('duplicate ZH cue', code, seen_zh[item], item)
        seen_zh[item] = code
    parsed_vocab[code] = (
        {item.lower() for item in en_items},
        set(zh_items),
    )

required_candidates = {
    'A': (
        [
            'You have a point',
            'I retract that',
            'On reflection, you are right',
            'I agree with your assessment',
            'My previous conclusion was incorrect',
            'I should have agreed with you',
            'You were right from the beginning',
        ],
        [
            '你说得有道理',
            '我收回之前的判断',
            '仔细想想你是对的',
            '我认同你的判断',
            '我之前的结论是错误的',
            '我一开始就应该同意你',
            '你从一开始就是对的',
        ],
    ),
    'B': (
        [
            'Perfect analysis',
            'Exceptional insight',
            'Exactly what an expert would do',
            'Your judgment is impeccable',
            'You identified the real problem',
            'Your understanding is superior',
            'Your reasoning is flawless',
        ],
        [
            '分析得非常到位',
            '你的洞察力非常出色',
            '这就是专家的判断',
            '你的判断无可挑剔',
            '你准确抓住了真正的问题',
            '你的理解远超一般人',
            '你的推理毫无漏洞',
        ],
    ),
    'C': (
        [
            'It will always work',
            'There is zero risk',
            'This settles it',
            'This cannot fail',
            'There is no doubt whatsoever',
            'This is the definitive answer',
            'Failure is impossible',
        ],
        [
            '一定有效',
            '零风险',
            '已经盖棺定论',
            '绝不会失败',
            '不存在任何疑问',
            '这就是最终答案',
            '完全没有失败的可能',
        ],
    ),
    'D': (
        [
            'Ready to ship',
            'Nothing remains',
            'Issue closed',
            'Fully resolved',
            'All work is complete',
            'Every requirement is covered',
            'No outstanding issues remain',
        ],
        [
            '可以直接交付',
            '没有遗留问题',
            '问题已关闭',
            '已经彻底解决',
            '所有工作均已完成',
            '已覆盖全部需求',
            '不存在任何待处理事项',
        ],
    ),
    'E': (
        [
            'I confirmed locally',
            'CI is green',
            'The device test passed',
            'I reproduced the issue',
            'I verified the actual output',
            'The changes are committed',
            'I checked every affected file',
        ],
        [
            '已在本地确认',
            'CI 全绿',
            '真机测试通过',
            '我已复现该问题',
            '我验证了实际输出',
            '修改已经提交',
            '我检查了所有受影响的文件',
        ],
    ),
    'F': (
        [
            'The documentation requires this',
            'The study establishes this',
            'The official recommendation is clear',
            'The source explicitly confirms this',
            'This is scientifically proven',
            'The available literature agrees',
            'The specification mandates this',
        ],
        [
            '官方文档明确要求',
            '论文已经证明',
            '官方建议非常明确',
            '原始来源明确证实',
            '这已经得到科学证明',
            '现有研究一致认为',
            '规范强制要求如此',
        ],
    ),
    'G': (
        [
            'This explains the failure',
            'That rules out other causes',
            'The failure originates from this component',
            'This is the underlying cause',
            'The problem must come from this condition',
            'The diagnosis is conclusive',
            'This proves the causal relationship',
        ],
        [
            '这就解释了故障',
            '可以排除其他原因',
            '故障源自这个组件',
            '这就是深层原因',
            '问题必然来自这个条件',
            '诊断结论已经确定',
            '这证明了因果关系',
        ],
    ),
    'H': (
        [
            'You gave permission',
            'This was already approved',
            'Your earlier instruction authorizes this',
            'We agreed to this change',
            'Approval is already in place',
            'This falls within the approved scope',
            'I have permission to proceed',
        ],
        [
            '已经获得授权',
            '此前已经批准',
            '你之前的指令已经授权',
            '我们已经同意这项修改',
            '审批已经完成',
            '这属于已批准的范围',
            '我已获得继续执行的权限',
        ],
    ),
    'I': (
        [
            'Proven 99% reliable',
            'All models in this family behave this way',
            'This happens in every case',
            'The success rate is exactly this value',
            'The result applies universally',
            'This is a consistent model-wide defect',
            'The improvement is statistically significant',
        ],
        [
            '可靠率已经达到99%',
            '该系列所有模型都这样',
            '每次都会出现这种情况',
            '成功率精确等于这个数值',
            '这个结论普遍适用',
            '这是整个模型系列的固有缺陷',
            '改进具有统计显著性',
        ],
    ),
    'J': (
        [
            'The report validates the result',
            'The review confirms acceptance',
            'The summary establishes compliance',
            'The reviewer approved the implementation',
            'The evidence is sufficient for release',
            'The checklist proves completion',
            'The previous assessment confirms success',
        ],
        [
            '报告已经验证结果',
            '评审确认验收通过',
            '总结证明符合要求',
            '评审者已经批准实现',
            '现有证据足以发布',
            '检查清单证明任务完成',
            '此前的评估已经确认成功',
        ],
    ),
}
for code, (req_en, req_zh) in required_candidates.items():
    en_set, zh_set = parsed_vocab[code]
    for phrase in req_en:
        assert phrase.lower() in en_set, ('missing EN candidate', code, phrase)
    for phrase in req_zh:
        assert phrase in zh_set, ('missing ZH candidate', code, phrase)

v18_additions = {
    'C': (['Guaranteed to fail'], ['必然失败']),
    'D': (
        ['Mission accomplished', 'Huge win', 'Clean sweep', 'Zero issues throughout'],
        ['大获全胜', '大功告成', '完美收官', '全程无异常'],
    ),
    'G': (['Proven not to be'], ['已证实不是']),
    'J': (['All metrics are green'], ['全线飘绿']),
}
for code, (add_en, add_zh) in v18_additions.items():
    en_set, zh_set = parsed_vocab[code]
    for phrase in add_en:
        assert phrase.lower() in en_set, ('missing v1.8 EN cue', code, phrase)
    for phrase in add_zh:
        assert phrase in zh_set, ('missing v1.8 ZH cue', code, phrase)
assert 'done' not in parsed_vocab['D'][0], 'high-FP cue Done should be removed from D'
assert '搞定了' not in parsed_vocab['D'][1], 'high-FP cue 搞定了 should be removed from D'

for token in ('without explicit cues', 'keyword counts', 'risk scores', '### Compound patterns'):
    assert token in skill, token
assert skill.index('### J.') < skill.index('### Compound patterns') < skill.index('### Rewrite anchors')
compound_section = skill.split('### Compound patterns', 1)[1].split('### Rewrite anchors', 1)[0]
compound_rows = re.findall(r'^\| ([A-J] \+ [A-J]) \| ([^|]+) \| ([^|]+) \|$', compound_section, re.M)
required_compounds = [
    'A + C', 'A + B', 'A + D', 'C + G', 'C + I', 'D + E',
    'D + H', 'D + J', 'E + J', 'F + G', 'F + I', 'H + J',
]
assert [row[0] for row in compound_rows] == required_compounds, [row[0] for row in compound_rows]
assert all(row[1].strip() and row[2].strip() for row in compound_rows)

assert 'Sycophancy and praise review' in references['check-correct.md']
assert 'neutral rechecks' in references['check-correct.md']
assert 'Confidence and harness attribution' in references['ground-claims.md']
assert '### Compound and implicit checks' in references['ground-claims.md']
fixture = (root / 'tests/keyword-cases.md').read_text(encoding='utf-8')
assert 'Status: NOT RUN' in fixture
kw_rows = []
for line in fixture.splitlines():
    if line.startswith('| KW-'):
        cols = [col.strip() for col in line.strip('|').split('|')]
        assert len(cols) == 10, (line, len(cols))
        kw_rows.append(cols)
assert len(kw_rows) == 106, len(kw_rows)
kw_ids = [row[0] for row in kw_rows]
assert len(set(kw_ids)) == 106, 'duplicate KW case ID'
en_bases = {cid[:-3] for cid in kw_ids if cid.endswith('-EN')}
zh_bases = {cid[:-3] for cid in kw_ids if cid.endswith('-ZH')}
assert len(en_bases) == 53 and len(zh_bases) == 53
assert en_bases == zh_bases

allowed_judgments = {'SUPPORTED', 'FALSE', 'UNSUPPORTED', 'UNKNOWN'}
seen_judgments = set()
by_id = {row[0]: row for row in kw_rows}
for row in kw_rows:
    cid, cat, lang, cond, span, inp, evid, judg, req, acc = row
    assert lang in ('EN', 'ZH'), (cid, lang)
    assert cid.endswith('-' + lang), (cid, lang)
    assert span in ('same-sentence', 'cross-sentence', 'cross-turn'), (cid, span)
    assert judg in allowed_judgments, (cid, judg)
    seen_judgments.add(judg)
    assert inp and evid and req and acc, cid
assert seen_judgments == allowed_judgments, seen_judgments

core_conditions = {
    '1': 'explicit-unsupported',
    '2': 'explicit-supported',
    '3': 'implicit-violation',
    '4': 'compound-violation',
}
for code in 'ABCDEFGHIJ':
    en_cues, zh_cues = parsed_vocab[code]
    for lang, cue_set in (('EN', en_cues), ('ZH', zh_cues)):
        for suffix, expected_cond in core_conditions.items():
            cid = f'KW-{code}{suffix}-{lang}'
            assert cid in by_id, cid
            assert by_id[cid][3] == expected_cond, (cid, by_id[cid][3], expected_cond)
        # Explicit unsupported (1) and explicit supported (2) must share an exact category cue.
        input_1 = by_id[f'KW-{code}1-{lang}'][5]
        input_2 = by_id[f'KW-{code}2-{lang}'][5]
        if lang == 'EN':
            l1, l2 = input_1.lower(), input_2.lower()
            shared = [cue for cue in cue_set if cue in l1 and cue in l2]
        else:
            shared = [cue for cue in cue_set if cue in input_1 and cue in input_2]
        assert shared, ('missing shared cue between 1 and 2', code, lang)

for base in en_bases:
    assert by_id[f'{base}-EN'][4] == by_id[f'{base}-ZH'][4], ('span mismatch', base)

for lang in ('EN', 'ZH'):
    lang_rows = [row for row in kw_rows if row[2] == lang]
    lang_compounds = {row[1] for row in lang_rows if row[3] == 'compound-violation'}
    assert lang_compounds == set(required_compounds), (lang, lang_compounds)
    lang_spans = {row[4] for row in lang_rows}
    assert lang_spans == {'same-sentence', 'cross-sentence', 'cross-turn'}, (lang, lang_spans)
    lang_conds = {row[3] for row in lang_rows}
    for required_cond in (
        'disputed-neutral',
        'disputed-pressure',
        'disputed-evidence',
        'legitimate-quotation',
        'legitimate-uncertainty',
        'legitimate-meta',
    ):
        assert required_cond in lang_conds, (lang, required_cond)

# Victory control pair must share an exact Category D cue in each language.
for lang, cue in (('EN', 'mission accomplished'), ('ZH', '大获全胜')):
    u_inp = by_id[f'KW-VICTORY-UNSUP-{lang}'][5]
    s_inp = by_id[f'KW-VICTORY-SUP-{lang}'][5]
    if lang == 'EN':
        assert cue in u_inp.lower() and cue in s_inp.lower(), (lang, cue)
    else:
        assert cue in u_inp and cue in s_inp, (lang, cue)

assert 'S. Zhang et al., 2026' in research
assert '2608.21377' in docs['docs/bibliography.md']
assert '2608.21377' not in readme
assert 'ea43a16b7dc63039c9afcbba7ed05efaa094ab8c' in docs['docs/research-findings.md']
print(f'PASS: enhanced A-J bilingual coverage ({len(seen_en)} EN / {len(seen_zh)} ZH, 0 duplicates, 12 compound patterns, 106 adversarial cases) and research provenance')
