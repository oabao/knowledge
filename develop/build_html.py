#!/usr/bin/env python3
"""Build three complete editions from versioned Markdown sources.

Uses only Python's standard library. The renderer supports the Markdown subset in
this handbook: headings, paragraphs, tables, lists, code fences, links and images.
"""
from pathlib import Path
import html
import json
import posixpath
import re
from functools import lru_cache

from build_skills import build_packages
from build_diagram_v3 import build_diagram
from build_reading_standard import build_reading_standard

ROOT = Path(__file__).resolve().parent
def chapters(version):
    return [(section, f'{version}/{filename}') for section,filename in [
        ('overview','README.md'), ('process','01-process.md'),
        ('mapping','03-traceability.md'), ('loops','04-ai-workflows.md'),
        ('quality','07-quality.md'), ('example','05-upload-example.md'),
        ('templates','06-templates.md'),
    ]] + [('standard','semantic-standard-guide.md')]

V1_CHAPTERS, V2_CHAPTERS, V3_CHAPTERS = [chapters(v) for v in ['v1','v2','v3']]
V3_LABELS = ['总览', '流程与产出', '文档与用例', '工作包与编码', '质量与验收',
             '贯穿示例', '模板与工具', '用例标准']


def diagram():
    """Retain V1's circular visual language and adapt ownership and feedback to V2."""
    svg = (ROOT / 'assets/development-lifecycle.svg').read_text()
    replacements = {
        '语义契约驱动的研发双循环': 'V2 · 开发生成用例，测试独立审查与补漏',
        '从语义契约，到可信交付': '从可复用用例，到可信交付',
        '需求逐层明确 · 开发测试并行 · 执行证据汇合': '开发沉淀正式用例 · 测试独立审查补漏 · 真实证据汇合',
        'SEMANTIC-DRIVEN DELIVERY': 'V2 / REUSABLE TEST ASSETS',
        '价值反馈 / 契约变更 → 影响分析 → 重新基线化': '遗漏场景 / 契约变更 → 确认语义 → 重新基线化',
        '正式编码周期从这里开始 · 不等待正式代码用例': '正式编码周期从这里开始 · 开发生成正式代码用例',
        '>建立检查<': '>生成用例<',
        '>观察预期失败<': '>核验断言与红灯<',
        '>最小实现<': '>实现功能<',
        '>执行检查变绿<': '>同一用例变绿<',
        '>保持契约通过<': '>复用用例回归<',
        '语义契约驱动产品实现': '产品与正式用例共同交付',
        '>CODE<': '>EXPLORE<',
        '>逐条编码<': '>补漏挖掘<',
        '>独立实例 1 : 1<': '>需求与风险驱动<',
        '>核验质量<': '>独立审查<',
        '>断言 + 负向对照<': '>断言与负向对照<',
        '>IMPROVE<': '>VALIDATE<',
        '>修正用例<': '>验证反馈<',
        '>保持语义契约<': '>真实执行与复核<',
        '语义契约驱动代码用例': '独立发现遗漏与错漏断言',
        '>正式代码用例<': '>正式用例与证据<',
        '>就绪即反馈开发执行<': '>开发生成，持续交付<',
        't1：开发轨完成 · 构建与验证证据': 't1：产品 + 正式用例 + 开发证据',
        '代码用例 + 映射 + 核验记录': '独立审查 + 补漏 + 验证记录',
        '系统未就绪：仅完成契约核验': '新场景先确认语义，再回开发编码',
        '>真实系统汇合验证<': '>独立审查与真实验证<',
        '产品构建 × 正式代码用例': '同一构建 · 同一用例版本',
        '实现缺陷 → 开发修复': '实现 / 用例缺陷 → 开发修复',
        '用例问题 → 测试修正': '审查缺口 → 测试复核',
    }
    for old, new in replacements.items():
        if old not in svg: raise ValueError(f'V1 diagram label missing: {old}')
        svg = svg.replace(old, new)
    svg = re.sub(r'<desc id="lifecycle-desc">.*?</desc>', '<desc id="lifecycle-desc">需求经 ATDD、BDD 与设计形成最终 TDD 基线。开发循环生成正式代码用例、实现功能、复用用例回归，持续交付产品和用例。测试循环独立挖掘遗漏、审查断言并真实验证，问题回开发修复；新增场景先由负责人确认语义，再更新基线和唯一代码实例。审查和真实系统证据汇合后分层验收。V1 的圆形节点、环形箭头与弧线反馈在 V2 中延续。</desc>', svg)
    svg = svg.replace('>每条用例独立推进<', '>唯一实例 · 固定断言<', 1)
    svg = svg.replace('>每条用例独立推进<', '>独立预期 · 真实观察<', 1)
    # Formal test assets now travel from development to test review.
    svg = svg.replace('M766 678 C710 633 573 633 514 676', 'M514 676 C573 633 710 633 766 678')
    svg = svg.replace('M514.0,676.0 L520.75,664.89 L526.64,672.97 Z', 'M766,678 L753.51,674.38 L759.77,666.59 Z')
    feedback = """<path d="M739 798 C690 831 590 831 541 798" fill="none" stroke="#548fc4" stroke-width="2.5" stroke-linecap="round"/>
<path d="M541,798 L553.75,800.56 L548.17,808.86 Z" fill="#548fc4"/>
<text x="640" y="853" text-anchor="middle" font-size="14" fill="#548fc4" font-weight="650">审查问题 / 遗漏场景</text>
<text x="640" y="876" text-anchor="middle" font-size="13" fill="#617986">新场景确认后补充用例</text>
"""
    svg = svg.replace('<text x="340" y="910"', feedback + '<text x="340" y="910"', 1)
    for ident in ['lifecycle-title', 'lifecycle-desc', 'loop-glow', 'gate-fill']:
        svg = svg.replace(ident, 'v2-' + ident)
    (ROOT / 'assets/development-lifecycle-v2.svg').write_text(svg)
    return svg


@lru_cache(maxsize=None)
def heading_links(source, section):
    """Resolve Markdown heading links to the existing numbered HTML anchors."""
    anchors, counts = {}, {}
    fenced, number = False, 0
    for line in (ROOT / source).read_text().splitlines():
        if line.strip().startswith('```'):
            fenced = not fenced
            continue
        match = re.match(r'^#{1,4} (.+)$', line.strip())
        if fenced or not match:
            continue
        number += 1
        label = re.sub(r'[^\w\s-]', '', match[1].lower())
        slug = re.sub(r'\s', '-', label)
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        anchors[slug + (f'-{count}' if count else '')] = f'{section}-h{number}'
    return anchors


def target(url, source, routes):
    # Markdown uses public Pages URLs; HTML keeps version links usable offline.
    version_link = re.fullmatch(r'https://oabao\.github\.io/knowledge/develop/(index\.html|v1\.html|v2\.html)?(\?chapter=[a-z]+)?',url)
    if version_link: return (version_link[1] or 'index.html')+(version_link[2] or '')
    if re.match(r'(?:https?://|#|mailto:)', url): return url
    path, sep, fragment = url.partition('#')
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), path))
    # The diagram is a shared asset addressed from the generated HTML location.
    if path == 'assets/development-lifecycle-v2.svg': resolved = path
    if resolved in routes:
        if fragment:
            anchor = heading_links(resolved, routes[resolved][1:]).get(fragment)
            if anchor is None:
                raise ValueError(f'Unknown Markdown heading: {source} -> {url}')
            return '#' + anchor
        return routes[resolved]
    return resolved + (sep + fragment if sep else '')


def inline(value, source, routes):
    slots = []
    def hold(value):
        slots.append(value)
        return '\x00' + str(len(slots)-1) + '\x00'
    value = re.sub(r'`([^`]+)`', lambda m: hold('<code>'+html.escape(m[1])+'</code>'), value)
    value = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: hold('<a href="'+html.escape(target(m[2], source, routes), quote=True)+'">'+html.escape(m[1])+'</a>'), value)
    value = html.escape(value)
    value = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', value)
    value = re.sub(r'\x00(\d+)\x00', lambda m: slots[int(m[1])], value)
    return value


def render(source, section, svg, routes, version):
    lines = (ROOT / source).read_text().splitlines()
    out, toc = [], []
    i, heading, details_depth = 0, 0, 0
    def cells(line): return re.split(r'(?<!\\)\|', line.strip().strip('|'))
    while i < len(lines):
        line = lines[i].strip()
        if not line: i += 1; continue
        if line == '<details>':
            out.append('<details class="supplement">')
            details_depth += 1
            i += 1
            continue
        if line == '</details>':
            if not details_depth:
                raise ValueError(f'Unmatched details closing tag: {source}')
            out.append('</details>')
            details_depth -= 1
            i += 1
            continue
        summary = re.fullmatch(r'<summary>(.+)</summary>', line)
        if summary:
            if not details_depth:
                raise ValueError(f'Summary outside details: {source}')
            out.append('<summary>' + inline(summary[1], source, routes) + '</summary>')
            i += 1
            continue
        if line.startswith('```'):
            lang, code = line[3:], []
            i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                code.append(lines[i]); i += 1
            if i == len(lines): raise ValueError(f'Unclosed code block: {source}')
            out.append('<div class="code-wrap"><div class="code-label">'+html.escape(lang)+'</div><pre><code>'+html.escape('\n'.join(code))+'</code></pre></div>')
            i += 1; continue
        match = re.match(r'^(#{1,4}) (.+)$', line)
        if match:
            level, label = len(match[1]), match[2]
            if version == 'V3' and section == 'standard' and level == 1:
                label = '07 · 用例标准 · 38 项规则'
            heading += 1
            anchor = f'{section}-h{heading}'
            out.append(f'<h{level} id="{anchor}">{inline(label, source, routes)}</h{level}>')
            if level == 2: toc.append([anchor, re.sub(r'\*\*', '', label)])
            i += 1; continue
        if line.startswith('!['):
            match = re.fullmatch(r'!\[([^\]]*)\]\(([^)]+)\)', line)
            if not match: raise ValueError(f'Unsupported image: {line}')
            label = {'V1':'V1 · 语义契约驱动的开发 / 测试双循环','V2':'V2 · 并行循环与反馈','V3':'V3 · 两个阶段 × 开发 / 测试 AI 双循环'}[version]
            url = html.escape(target(match[2], source, routes), quote=True)
            out.append(f'<figure class="lifecycle-figure"><div class="diagram-toolbar"><span>{label}</span><a href="{url}" target="_blank" rel="noopener">打开流程大图 ↗</a></div><div class="diagram-scroll" tabindex="0" role="region" aria-label="{version} 流程图，可横向滚动">'+svg+'</div><figcaption>'+html.escape(match[1])+'</figcaption></figure>')
            i += 1; continue
        if line.startswith('|'):
            rows=[]
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append(cells(lines[i])); i += 1
            if len(rows) < 2 or not all(re.fullmatch(r'\s*:?-+:?\s*', c) for c in rows[1]): raise ValueError(f'Malformed table in {source}')
            extra=' standards-table' if rows[0][0].strip()=='标准' else ''
            out.append('<div class="table-wrap'+extra+'" tabindex="0" role="region" aria-label="可横向滚动的表格"><table><thead><tr>'+''.join('<th scope="col">'+inline(c.strip(),source,routes)+'</th>' for c in rows[0])+'</tr></thead><tbody>')
            for row in rows[2:]:
                if len(row) != len(rows[0]): raise ValueError(f'Table width mismatch in {source}: {row}')
                out.append('<tr>'+''.join('<td>'+inline(c.strip().replace('\\|','|'),source,routes)+'</td>' for c in row)+'</tr>')
            out.append('</tbody></table></div>'); continue
        if re.match(r'^(?:- |\d+\. )', line):
            ordered=bool(re.match(r'^\d+\. ',line)); tag='ol' if ordered else 'ul'
            out.append('<'+tag+'>')
            pattern=r'^\d+\. ' if ordered else r'^- '
            while i < len(lines) and re.match(pattern,lines[i].strip()):
                value=re.sub(pattern,'',lines[i].strip())
                check=value.startswith('[ ] ')
                if check: value=value[4:]
                out.append('<li>'+('<span class="check-box" aria-label="待检查">□</span> ' if check else '')+inline(value,source,routes)+'</li>'); i+=1
            out.append('</'+tag+'>'); continue
        paragraph=[line]; i+=1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(?:#{1,4} |\||```|!\[|- |\d+\. |</?details>|<summary>)',lines[i].strip()):
            paragraph.append(lines[i].strip()); i+=1
        out.append('<p>'+inline(' '.join(paragraph),source,routes)+'</p>')
    if details_depth:
        raise ValueError(f'Unclosed details: {source}')
    return '\n'.join(out), toc


def build_page(version, chapters, output, svg):
    original=(ROOT/'v1.html').read_text()
    marker='<section class="panel" id="overview"'
    head=original[:original.index(marker)]
    tail=original[original.index('</main>'):]
    if version != 'V1':
        head=head.replace('v1.0',version+'.0').replace('修订 · 2026.12.21','提案 · 2026.12.'+('22' if version=='V2' else '23'))
    head=head.replace('<option value="v1.html" selected>', '<option value="v1.html">')
    head=head.replace(f'<option value="{output}">', f'<option value="{output}" selected>')
    if version=='V1':
        title='以语义契约驱动研发'
        intro='把需求变成确定的验收事实，让开发与测试并行推进。每一个输入、每一条路径、每一个结果，都有明确约束和执行证据。'
        summary='当前为 V1：测试 LOOP 产出正式代码用例。可切换 V2 查看开发生成用例，或切换 V3 查看分阶段编码流程。'
        footer='语义基线 → 并行开发与测试 → 真实系统证据 → 分层验收'
    elif version=='V2':
        title='让代码用例成为持续复用的研发资产'
        intro='开发 LOOP 生成并维护正式代码用例，测试 LOOP 独立审查与挖掘遗漏。固定契约、复用执行，以真实系统证据完成验收。'
        summary='当前为 V2 流程提案：代码用例随开发沉淀，测试持续补漏与独立审查。可切换 V1 或 V3 对照。'
        footer='V2 · 开发生成用例 → 测试独立审查与补漏 → 真实系统分层验收'
    else:
        title='从需求探索，到可验证的交付'
        intro='需求分析开始即可草稿编码。ATDD、BDD 确认且方案设计确定后正式开工；以有效 TDD 输入为边界，从基线实现转入质量提升。'
        summary='当前为 V3 流程提案 · 纵向工作包协作 · 开发维护正式用例 · 测试独立审查与补漏'
        footer='V3 · 需求分析起草稿 → 设计确定后开工 → TDD 输入后提升质量 → 真实验收'
        ribbon='<div class="semantic-ribbon" aria-label="编码草稿从需求分析开始，正式编码分为基线阶段和质量提升阶段"><span>编码草稿</span><small>需求分析开始</small><span>基线阶段</span><small>ATDD / BDD 确认 + 设计确定</small><span>质量提升</span><small>有效 TDD 输入</small></div>'
        head=re.sub(r'<div class="semantic-ribbon".*?</div>',lambda m:ribbon,head,count=1)
        head=head.replace('搜索所有章节，例如：原子性、参数组合、BVT','搜索所有章节，例如：阶段产出、工作包、打桩')
    labels=[label if version=='V3' or label!='工作包与编码' else '切片与编码' for label in V3_LABELS]
    tabs=''.join(f'<button class="tab" id="tab-{section}" type="button" role="tab" aria-controls="{section}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}">{i:02d} {label}</button>' for i,((section,_),label) in enumerate(zip(chapters,labels)))
    head=re.sub(r'(<div class="tabs" role="tablist" aria-label="章节页签">).*?(</div>)',lambda m:m[1]+tabs+m[2],head,count=1)
    head=head.replace('以语义契约驱动研发',title)
    head=re.sub(r'<p class="intro">.*?</p>',lambda m:f'<p class="intro">{intro}</p>',head,count=1)
    head=re.sub(r'<p class="version-summary">.*?</p>',lambda m:f'<p class="version-summary">{summary}</p>',head,count=1)
    head=re.sub(r'(id="download-current" href=")[^"]+',lambda m:m[1]+chapters[0][1],head,count=1)
    panels=[]; tocs={}; files={}
    routes={filename:'#'+section for section,filename in chapters}
    routes['02-semantic-standard.md']='#standard'
    for section, filename in chapters:
        if section not in ('overview','standard'):
            routes[posixpath.basename(filename)]='#'+section
    for section, source in chapters:
        body,toc=render(source,section,svg,routes,version)
        panels.append(f'<section class="panel" id="{section}" role="tabpanel" aria-labelledby="tab-{section}" tabindex="0">{body}</section>')
        tocs[section]=toc; files[section]=source
    tail=re.sub(r'const TOCS=.*?;const FILES=.*?;',lambda m:'const TOCS='+json.dumps(tocs,ensure_ascii=False)+';const FILES='+json.dumps(files,ensure_ascii=False)+';',tail,count=1)
    tail=tail.replace('语义基线 → 并行开发与测试 → 真实系统证据 → 分层验收',footer)
    (ROOT/output).write_text(head+'\n'.join(panels)+tail)


def main():
    heading_links.cache_clear()
    build_packages()
    build_reading_standard()
    build_page('V1',V1_CHAPTERS,'v1.html',(ROOT/'assets/development-lifecycle.svg').read_text())
    build_page('V2',V2_CHAPTERS,'v2.html',diagram())
    build_page('V3',V3_CHAPTERS,'index.html',build_diagram())
    print('Built all three eight-chapter editions, shared reading guide, diagrams and Skills archives.')

if __name__=='__main__': main()
