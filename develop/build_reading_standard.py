"""Build a teaching-first reading order without changing the shared 38 rules."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def build_reading_standard():
    original=(ROOT/'02-semantic-standard.md').read_text()
    pieces=re.split(r'^## \d+\. .*\n',original,flags=re.M)
    sections={i:s.strip() for i,s in enumerate(pieces[1:],1)}
    examples=sections[10].split('### 完整正例 A',1)[1]
    example_a, rest=examples.split('### 完整正例 B',1)
    rules=[]
    for i,label in enumerate(['目标与边界','输入','过程','输出与验收','观察与证据','隔离与复现','追踪与交付'],2):
        rules.append('### '+label+'\n\n'+sections[i])
    content=[
        ('什么是合格的语义用例',sections[1].replace('第 10 节','第 2、5 节')),
        ('一条完整用例及其结构','以下为教学记录，未接入真实产品。先观察身份、来源、前置、输入、动作、联合条件、观察与清理怎样连成一条可执行契约。\n\n### 完整正例 A '+example_a.strip()+'\n\n阅读要点：独立预期来自确认依据；C1…Cn 联合判定同一命题；观察范围与验收范围一致；清理和失败证据也属于记录。'),
        ('实际编写顺序',sections[9].replace('第 03 章','“文档与用例”页')),
        ('按维度查阅 38 项规则','下面保留共享标准的全部规则、编号和判定内容。先按例子理解结构，再针对具体字段查表。\n\n'+'\n\n'.join(rules)),
        ('更多正反例与评审结论','### 完整正例 B '+rest.strip()+'\n\n### 作出评审结论\n\n'+sections[11]),
    ]
    text='# 07 · 用例标准\n\n本页先用完整例子解释写法，再提供 38 项规则供查阅。三个流程版本使用相同的确定性与证据要求。\n\n'
    text+='\n\n'.join(f'## {i}. {title}\n\n{body}' for i,(title,body) in enumerate(content,1))+'\n'
    # Every normative table row must remain byte-identical to the source.
    rows=lambda s:re.findall(r'^\| [GIPOVRM]-\d\d .*$',s,re.M)
    assert rows(text)==rows(original) and len(rows(text))==38
    (ROOT/'semantic-standard-guide.md').write_text(text)
