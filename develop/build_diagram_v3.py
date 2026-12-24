#!/usr/bin/env python3
"""V3: two stages, with independent development/testing loops in each stage."""
from pathlib import Path
from html import escape
from math import cos, sin, radians

ROOT = Path(__file__).resolve().parent
INK, MUTED, DEV, QA, GOLD = '#193a49', '#617986', '#178b82', '#6574ba', '#b9852b'


def build_diagram():
    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 2250" width="1280" height="2250" role="img" aria-labelledby="v3-title v3-desc">
<title id="v3-title">V3 · 两阶段编码，开发与测试 AI 双循环持续协作</title>
<desc id="v3-desc">用户需求分析开始即可草稿编码。ATDD、BDD 确认且设计确定后正式开工。基线阶段：开发 AI 循环实现功能、基础自测、修正缺口；测试 AI 独立循环细化 TDD 语义、挖掘遗漏、推动负责人评审，并对已有增量提前检查。有效 TDD 输入后，对应范围进入质量提升。开发 AI 校准正式代码用例、修复实现、复用回归；测试 AI 审查用例、真实验证、挖掘补漏。开发向测试交付构建、代码用例和证据，测试反馈缺陷、错漏断言及确认后的新场景。两轨证据汇合，经真实验收后交付。四个环是同一开发和测试角色在两个阶段的职责展开，不表示四支团队或测试到第二阶段才介入。</desc>
<defs><radialGradient id="v3-glow"><stop stop-color="#f0f6f6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><linearGradient id="v3-gate" x2="1" y2="1"><stop stop-color="#205a67"/><stop offset="1" stop-color="#173d4b"/></linearGradient></defs>
<g font-family="-apple-system,BlinkMacSystemFont,PingFang SC,Microsoft YaHei,sans-serif"><path d="M0 0H1280V2250H0Z" fill="#fff"/>''']

    def text(x,y,value,size=15,color=MUTED,weight=400,anchor='middle'):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(value)}</text>')

    def path(d,color='#9ab2bb',width=2.5,dash=False):
        parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"'+(' stroke-dasharray="6 8"' if dash else '')+'/>')

    def tip(x,y,angle,color,length=12,half_width=5):
        a=radians(angle); bx,by=x-length*cos(a),y-length*sin(a)
        parts.append(f'<path d="M{x:.1f},{y:.1f} L{bx+half_width*sin(a):.1f},{by-half_width*cos(a):.1f} L{bx-half_width*sin(a):.1f},{by+half_width*cos(a):.1f}Z" fill="{color}"/>')

    def circle(x,y,label,title,fill,color):
        parts.append(f'<circle cx="{x}" cy="{y}" r="67" fill="#f7fafa"/><circle cx="{x}" cy="{y}" r="60" fill="{fill}"/>')
        text(x,y-9,label,12,color,700); text(x,y+19,title,20,INK,650)

    def gate(x,y,rx,title,detail,light=False):
        fill='#f1eef8' if light else 'url(#v3-gate)'
        parts.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="51" fill="{fill}"/>')
        text(x,y-5,title,23,'#65518e' if light else '#fff',700)
        text(x,y+24,detail,14,'#786895' if light else '#cce4e0')

    def ring(ident,cx,cy,role,subtitle,color,nodes):
        parts.append(f'<g id="{ident}" role="group" aria-label="{escape(role+subtitle)}"><circle cx="{cx}" cy="{cy}" r="213" fill="url(#v3-glow)"/><circle cx="{cx}" cy="{cy}" r="154" fill="none" stroke="#e9efef" stroke-width="2"/>')
        colors=[DEV,'#438dab','#6f9a82'] if color==DEV else [QA,'#548fc4','#9a75b2']
        fills=['#e5f4ef','#eaf3f8','#edf3eb'] if color==DEV else ['#eeedf9','#eaf2fb','#f4edf7']
        for (start,end),shade in zip([(-68,8),(52,128),(172,248)],colors):
            x1,y1=cx+154*cos(radians(start)),cy+154*sin(radians(start))
            x2,y2=cx+154*cos(radians(end)),cy+154*sin(radians(end))
            path(f'M{x1:.1f} {y1:.1f} A154 154 0 0 1 {x2:.1f} {y2:.1f}',shade,12)
            tip(x2,y2,end+90,shade,23,14)
        for angle,(label,detail),shade,fill in zip([-90,30,150],nodes,colors,fills):
            x,y=round(cx+154*cos(radians(angle))),round(cy+154*sin(radians(angle)))
            parts.append(f'<circle cx="{x}" cy="{y}" r="58" fill="#fff"/><circle cx="{x}" cy="{y}" r="51" fill="{fill}"/>')
            text(x,y-3,label,18,INK,650); text(x,y+20,detail,12,shade)
        text(cx,cy-9,role,25,color,700); text(cx,cy+21,subtitle,14)
        parts.append('</g>')

    def exchange(cy,forward,backward,note):
        path(f'M490 {cy-61} C553 {cy-100} 727 {cy-100} 790 {cy-61}',DEV)
        tip(790,cy-61,32,DEV); text(640,cy-106,forward,14,DEV,550)
        path(f'M790 {cy+37} C722 {cy+80} 558 {cy+80} 490 {cy+37}',QA)
        tip(490,cy+37,212,QA); text(640,cy+99,backward,14,QA,550); text(640,cy+122,note,12)

    text(80,61,'两个阶段，始终双循环',32,INK,700,'start')
    text(80,95,'开发持续实现与修复 · 测试独立细化、审查与补漏 · 职责随阶段演进',16,anchor='start')
    text(1190,60,'V3 / DUAL AI LOOPS',11,weight=650,anchor='end')
    text(80,143,'需求与设计形成期',14,INK,650,'start')
    text(1190,143,'编码草稿从需求分析开始',14,GOLD,550,'end')
    for x,label,title,fill,color,output in [
        (220,'ATDD','用户需求','#e5f4ef',DEV,'原始文档 · UR 清单 · ATDD'),
        (640,'BDD','系统需求','#eaf2fb','#548fc4','原始文档 · SR 清单 · BDD'),
        (1060,'DESIGN','方案设计','#eeedf9',QA,'设计原文 · DES 清单 · TDD 草案')]:
        circle(x,230,label,title,fill,color); text(x,322,output,14)
    path('M287 220 C378 173 482 173 573 220',DEV); tip(573,220,28,DEV)
    path('M707 220 C798 173 902 173 993 220','#548fc4'); tip(993,220,28,'#548fc4')
    path('M153 230 C105 230 105 361 180 361 H1100',GOLD,2,True); tip(1100,361,0,GOLD)
    text(640,389,'草稿编码与分析设计并行：验证假设、反馈发现，正式开工后核查复用',14,GOLD)
    path('M1127 241 C1200 241 1210 290 1210 350 C1210 420 1080 458 913 458'); tip(913,458,180,'#9ab2bb')
    gate(640,458,272,'t0 · 正式编码开工','当前工作包 ATDD、BDD 已确认 + 方案设计确定')
    path('M520 502 C470 548 340 532 340 667',DEV); tip(340,667,90,DEV)
    path('M760 502 C810 548 940 532 940 667',QA); tip(940,667,90,QA)
    text(640,547,'开发与测试同步推进，无需等待全量 TDD',14)
    text(80,604,'01',15,DEV,700,'start'); text(120,605,'基线阶段',23,INK,700,'start')
    text(640,640,'开发形成基础实现；测试完善验收依据与验证准备',15)
    ring('v3-baseline-dev',340,880,'开发 AI LOOP','实现与基础自测',DEV,[('实现功能','按确认设计推进'),('基础自测','启动 · 连通 · 行为'),('修正缺口','反馈设计与假设')])
    ring('v3-baseline-test',940,880,'测试 AI LOOP','细化语义与独立补漏',QA,[('细化语义','TDD 与观察契约'),('独立补漏','原文 · 边界 · 风险'),('推动评审','负责人确认批次')])
    exchange(880,'运行切片 · 假设与缺口','语义澄清 · 风险反馈','已有增量可提前审查与验证')
    text(340,1078,'形成可追踪实现，持续做基础检查',14,DEV,550)
    text(940,1078,'分批交付语义；准备环境、数据与观察',14,QA,550)
    path('M340 1097 C340 1138 409 1156 449 1179',DEV); tip(449,1179,30,DEV)
    path('M940 1097 C940 1138 871 1156 831 1179',QA); tip(831,1179,150,QA)
    text(296,1156,'保留当前实现',13,DEV); text(984,1156,'评审通过的 TDD',13,QA)
    gate(640,1214,245,'tTDD · 有效 TDD 输入','同版本 · 已评审 · 可执行语义 · 范围明确',True)
    text(640,1290,'对应增量即切换，不等待首轮整体完成',14)
    text(640,1313,'其余增量继续基线；允许包内混合状态',13)
    path('M477 1251 C420 1304 340 1308 340 1357',DEV); tip(340,1357,90,DEV)
    path('M803 1251 C860 1304 940 1308 940 1357',QA); tip(940,1357,90,QA)
    text(80,1314,'02',15,DEV,700,'start'); text(120,1315,'质量提升阶段',23,INK,700,'start')
    ring('v3-quality-dev',340,1570,'开发 AI LOOP','代码与正式用例共同收敛',DEV,[('校准用例','一语义 · 一实例'),('修复实现','补齐功能与缺陷'),('复用回归','固定断言与预期')])
    ring('v3-quality-test',940,1570,'测试 AI LOOP','审查准确性与真实验证',QA,[('审查用例','断言 · 映射 · 检错'),('真实验证','模块 → 集成 → E2E'),('挖掘补漏','新场景与风险')])
    exchange(1570,'构建 · 代码用例 · 执行证据','缺陷 / 错漏断言 / 新场景','新增场景先确认语义，再回开发')
    text(340,1768,'交付产品代码、正式实例与回归证据',14,DEV,550)
    text(940,1768,'交付独立审查、补漏与真实执行证据',14,QA,550)
    path('M340 1791 C340 1826 404 1861 438 1881',DEV); tip(438,1881,30,DEV)
    path('M940 1791 C940 1826 876 1861 842 1881',QA); tip(842,1881,150,QA)
    text(640,1832,'同一构建 · 同一语义 / 用例版本 · 两轨证据汇合',14)
    gate(640,1920,252,'真实系统验收','TDD 全条件验证 + ATDD / BDD 直接证据')
    text(546,2006,'临时桩退出后重验',14,anchor='end')
    text(734,2006,'失败、阻塞、未执行不计通过',14,anchor='start')
    path('M389 1920 C92 1920 92 1582 184 1578',DEV,2,True); tip(184,1578,-3,DEV)
    path('M891 1920 C1188 1920 1188 1582 1096 1578',QA,2,True); tip(1096,1578,183,QA)
    text(260,1805,'实现 / 用例修复',12,DEV); text(1020,1805,'审查 / 证据复核',12,QA)
    path('M640 1972 V2044',DEV); tip(640,2044,90,DEV)
    parts.append('<circle cx="640" cy="2094" r="43" fill="#e5f4ef"/>')
    text(640,2087,'tDone',14,DEV,700); text(640,2111,'交付',18,INK,650)
    text(465,2100,'全部承诺范围达标',14,anchor='end'); text(815,2100,'保留版本与验收记录',14,anchor='start')
    path('M640 2138 C640 2160 700 2160 740 2160 H1170 Q1240 2160 1240 2090 V250 Q1240 200 1190 218 L1127 225',QA,1.8,True); tip(1127,225,174,QA)
    text(640,2181,'变更回溯：原文 → 条目 → 语义用例 → 代码与证据',14,QA,550)
    text(640,2221,'纵向工作包独立推进 · TDD 提前就绪时基线阶段可为零 · 测试始终保持独立判断',12)
    parts.append('</g></svg>')
    svg='\n'.join(parts)
    (ROOT/'assets/development-lifecycle-v3.svg').write_text(svg)
    return svg


if __name__ == '__main__':
    build_diagram()
