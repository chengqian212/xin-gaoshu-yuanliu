"""从UTF-8正文、代码和草图标记组装当前初稿；不执行教材代码。"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import nbformat
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
REVISION = '2026-12-22-github-v1'
NOTEBOOK = 'notebook/N7-1_悬链线.ipynb'


def publication():
    path = ROOT / '制作材料/GitHub发布配置.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}


def resource_url(relative_path, kind='image'):
    settings = publication()
    if settings.get('resource_mode') != 'github':
        return '../' + relative_path
    base = settings['pages_base'] if kind in ('interactive', 'video', 'script') else settings['raw_base']
    url = base.rstrip('/') + '/' + quote(relative_path, safe='/')
    if kind in ('interactive', 'video', 'script'):
        url += '?v=' + settings['assets_commit'][:12]
    return url


def build():
    previous = {c.id: c for c in nbformat.read(ROOT / NOTEBOOK, as_version=4).cells} if (ROOT / NOTEBOOK).exists() else {}
    text = (ROOT / '源稿/正文.md').read_text(encoding='utf-8')
    code = (ROOT / '源稿/实验.py').read_text(encoding='utf-8')
    assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text + code)
    sections = re.split(r'^# %% (\w+)\s*$', code, flags=re.M)
    blocks = {sections[i]: sections[i + 1].strip() for i in range(1, len(sections), 2)}
    chunks = re.split(r'<!-- (cell|code): ([\w-]+) -->', text)
    cells, config, resources = [], [], []
    marks = re.compile(r'<!-- (figure|video|interactive): ([\w-]+) \| (.*?) -->')
    for i in range(1, len(chunks), 3):
        kind, cid, body = chunks[i:i + 3]
        if kind == 'code':
            assert not body.strip(), cid
            cell = nbformat.v4.new_code_cell(blocks[cid], id=cid)
            old = previous.get(cid)
            if old and old.cell_type == 'code' and old.source == cell.source:
                cell.outputs = old.outputs
                cell.execution_count = old.execution_count
        else:
            for typ, rid, purpose in marks.findall(body):
                folder, suffix = {'figure': ('图示', 'png'), 'video': ('视频', 'mp4'),
                                  'interactive': ('交互', 'html')}[typ]
                item = {'id': rid, 'type': {'figure': 'image', 'video': 'video', 'interactive': 'interactive'}[typ],
                        'storage': 'file', 'path': f'../{folder}/{rid}.{suffix}', 'cell_id': cid,
                        'status': 'produced', 'required': True, 'purpose': purpose,
                        'checks': {'functional': False, 'frontend': False}, 'evidence': ''}
                if rid == 'F7-1-genealogy':
                    item['role'] = 'genealogy'
                if typ == 'interactive':
                    item['role'] = 'entry_model'
                if typ == 'video':
                    item.update(source_path='../Manim源码/video_scene.py', scene_name='CatenaryBalance',
                                render_command='python -m manim -qm video_scene.py CatenaryBalance')
                if publication().get('resource_mode') == 'github':
                    item.update(storage='url', url=resource_url(f'{folder}/{rid}.{suffix}', item['type']),
                                repository_path=f'N7-1/{folder}/{rid}.{suffix}',
                                assets_commit=publication()['assets_commit'])
                resources.append(item)
            def sketch(m):
                typ, rid = m.group(1), m.group(2)
                if typ == 'figure':
                    captions = {
                        'opening':'两枚同高钉子之间的整段链条，最低点位于中间。',
                        'outline':'在相同水平位置比较链条描点与抛物线的高度。',
                        'force':'先找出被截出的链段，再读两端拉力及链段重量。',
                        'weight':'水平投影相同，实际链段长度还需分别计算。',
                        'chord':'短弦与水平、竖直增量组成直角三角形。',
                        'history':'对应的两个指数高度取平均，给出中间曲线上的点。',
                        'integrate':'先求斜率，再累计斜率得到高度。',
                        'solution':'从曲线求出导数，再核对它们与方程的关系。',
                        'approx':'两曲线最低点相同，比较同一横坐标处的高度差。',
                        'residual':'分别在最低点及两侧位置检查平衡关系。',
                        'genealogy':'挂链描线、精确形状征题、1691年解答及现代数学表达。图中H1、H2、H3、A2的题名和原文链接见参考阅读。',
                        'shift':'整条曲线上移后，对应位置的切线仍互相平行。',
                        'conditions':'固定参数下的曲线族，需要具体条件选定一条。',
                        'fixed':'支点与链长保持相同，右图的形状留待预测和检验。',
                        'release':'半跨、总长与下垂量是三种不同的长度。',
                        'length':'同一对支点下的三种链长，注意最低点的位置。',
                        'ratio':'同一射线上的点具有相同比值，按方程规则画短切线。',
                        'substitution':'把比值当新未知量，经过乘积求导回到分离变量。',
                        'product':'边长同时改变，面积变化含两条窄带和一个小角块。',
                        'review':'变化关系、函数解与具体条件共同回答链条问题。',
                        'arch-intro':'悬挂链与倒置拱的几何对应，受力性质分别为拉与压。',
                        'arch-force':'两端作用力方向留待补画，分别检查链段和拱段。',
                        'arch-load':'集中配重改变后，原绳形是否还保持平衡，需要逐节点检查。',
                        'arch-model':'高迪悬挂模型、照片倒置和建筑构形的对应，自绘示意。',
                        'energy-intro':'把小段重量乘中点高度，再累计整条链的势能。',
                        'energy-length':'同一对端点下，中间节点降低会使两段长度改变。',
                        'energy-candidates':'先检查三种折线是否满足相同端点和链节长度。',
                        'energy-refine':'在给定链节上加分点，保持原来的折线形状。'}
                    caption = captions[rid.removeprefix('F7-1-')]
                    return f'![{caption}]({resource_url(f"图示/{rid}.png")})\n\n{caption}'
                if typ == 'video':
                    url = resource_url(f'视频/{rid}.mp4', 'video')
                    poster = resource_url('图示/F7-1-force.png')
                    return f'[观看：链段平衡到形状方程]({url})\n\n<video controls preload="metadata" width="900" poster="{poster}" src="{url}"></video>\n\n从截取链段开始，依次看拉力分量、切线斜率、短弦的变化比，最后把弧长变化率代入方程。'
                return f'[打开“挂链条”实验]({resource_url(f"交互/{rid}.html", "interactive")})'
            body = marks.sub(sketch, body)
            cell = nbformat.v4.new_markdown_cell(body.strip(), id=cid)
        cells.append(cell)
        config.append({'cell_id': cid, 'type': cell.cell_type,
                       'source': '源稿/正文.md' if kind == 'cell' else '源稿/实验.py', 'section': cid})
    ids = [c.id for c in cells]
    assert len(ids) == len(set(ids))
    assert len(blocks) == sum(c.cell_type == 'code' for c in cells)
    assert len(resources) == len({r['id'] for r in resources})
    book = nbformat.v4.new_notebook(cells=cells, metadata={
        'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
        'language_info': {'name': 'python', 'version': '3.12'},
        'title': '7-1 悬链线', 'revision': REVISION, 'stage': 'final',
        'source_mode': 'source-files', 'resource_status': 'produced',
        'resource_mode': publication().get('resource_mode', 'file')})
    nbformat.validate(book)
    nbformat.write(book, ROOT / NOTEBOOK)
    (ROOT / '制作材料/构建配置.json').write_text(json.dumps({
        'mode': 'source-files', 'revision': REVISION, 'notebook': NOTEBOOK, 'cells': config},
        ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    requirements = json.loads((ROOT / '素材清单.json').read_text(encoding='utf-8'))['requirements']
    requirements['outline_source'] = '资料与大纲/总体大纲/《高数源流·上册总体大纲初稿》.md，第七章7-1；制作材料/单元方案.html，2026-12-22-plan-v2。入口挂链条1、深入0、HTML1、前沿2、视频1。'
    requirements.update(entry_model_count=1, deep_model_count=0, html_count=1, frontier_card_count=2, video_count=1)
    definitions = [('EX02', 'task02', 'exp02'), ('EX04', 'task04', 'exp04'),
                   ('EX07', 'task07', 'exp07'), ('EX09', 'task09', 'exp09'),
                   ('EX-P5', 'card-p5', 'p5_experiment')]
    groups = [(['opening', 'act1'], []),
              (['act2', 'equation'], []),
              (['act3', 'derivation', 'solution-check', 'task02', 'explain02', 'task04', 'explain04'], ['EX02', 'EX04']),
              (['act4', 'conditions', 'conditions-html', 'task07', 'explain07'], ['EX07']),
              (['act5', 'homogeneous', 'task09', 'explain09', 'review'], ['EX09'])]
    components = {'opening': ['opening'], 'story': ['act1', 'act2', 'act3'],
                  'thought_experiment': ['conditions-html'],
                  'prediction': ['task02', 'conditions-html'], 'core_calculation': ['task02', 'task09'],
                  'modern_comparison': ['equation', 'solution-check', 'conditions', 'homogeneous'],
                  'explanation': ['explain02', 'explain04', 'explain07', 'explain09', 'review'],
                  'completion': ['completion-title'], 'frontier_cards': ['card-p4', 'card-p5']}
    manifest = {'notebook': NOTEBOOK, 'revision': REVISION, 'stage': 'final', 'requirements': requirements,
                'components': components, 'resources': resources,
                'learning_design': {
                    'experiments': [{'id': a, 'task_cells': [b], 'code_cells': [c]} for a, b, c in definitions],
                    'steps': [{'id': f'act-{i}', 'cell_ids': g, 'experiment_ids': e}
                              for i, (g, e) in enumerate(groups, 1)]}}
    (ROOT / '素材清单.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    problem_path = ROOT / '问题轨道/problems.json'
    previous = json.loads(problem_path.read_text(encoding='utf-8'))
    locations = {}
    for cell in cells:
        if cell.cell_type != 'markdown':
            continue
        for pid in dict.fromkeys(re.findall(r'(?<![\w-])7-1-[EYCJPQG]\d+(?!\d)', cell.source)):
            locations.setdefault(pid, []).append(cell.id)
    names = {'E1': '链条描线与抛物线', 'E2': '链段重量与长度', 'E4': '相同斜率与不同高度',
             'E3': '固定支点与链长后的重量变化', 'Y1': '观察范围减半，差别缩小多少', 'Y3': '重链的形状与拉力',
             'C1': '区间最大高度差', 'E5': '射线上的斜率', 'C3': '代换后的求导检查',
             'P4': '悬链线拱（高迪）', 'P5': '变分法'}
    answers = {'E1': 'thought-e1', 'E2': 'thought-e2', 'E4': 'thought-e4', 'E3': 'conditions-html',
               'Y3': 'conditions-html', 'Y1': 'explain02', 'C1': 'explain02', 'E5': 'thought-e5',
               'C3': 'explain09', 'P4': 'card-p4', 'P5': 'p5-close'}
    problems = []
    for pid, cids in locations.items():
        short = pid.removeprefix('7-1-')
        cids = list(dict.fromkeys(cids))
        scoring = ('EX02中answer_gap为空则未作答；有限实数；绝对误差<=1e-8米；参数改变后按当前参数重新核对。'
                   if short == 'C1' else 'EX09中answer_slope为空则未作答；有限实数；绝对误差<=1e-5；参数改变后按当前参数重新核对。'
                   if short == 'C3' else '按本题三层折叠提示与完整解答/评价依据自查，不计入自动数值汇总。')
        related = [r['id'] for r in resources if r['cell_id'] in cids]
        src = ('A1，官方展览The funicular system，见references与单元方案来源表' if short == 'P4' else
               'A2，Fowler教学原文The Catenary；折线是自编教学模型' if short == 'P5' else
               '自编教学任务；同济第八版7.1—7.3及H1—H3/A2依据见references与单元方案来源表')
        problems.append({'问题 ID': pid, '轨道与级别': '③开放' if short.startswith('P') else '②迁移',
                         '标题': names[short], '相关教材位置': ';'.join(f'{NOTEBOOK}#{c}' for c in cids),
                         '前置建议': '高中数学及本节已解释的前文，见对应题面', '判分方式': scoring,
                         '参考解法': f'{NOTEBOOK}#{answers[short]}',
                         '资源': '；'.join(next(r.get('url',r['path'].removeprefix('../')) for r in resources if r['id']==rid) for rid in related),
                         '来源与更新时间': src + '；2026-12-22', '状态': '在架', '过程文档要求': ''})
    active = set(locations)
    for old in previous:
        if old['问题 ID'] not in active:
            archived = dict(old)
            archived['状态'] = '历史停用'
            archived['相关教材位置'] = '制作材料/draft-历史题库.json中的同ID条目（历史位置，不代表当前正文）'
            archived['参考解法'] = '制作材料/draft-历史题库.json中的同ID原记录，仅供历史追溯'
            archived['资源'] = '历史记录，未纳入本轮初稿'
            problems.append(archived)
    problem_path.write_text(json.dumps(problems, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return book, manifest


def export_preview(book):
    from nbconvert import HTMLExporter
    remote = publication().get('resource_mode') == 'github'
    mathjax = resource_url('资源/mathjax/tex-svg.js', 'script') if remote else '资源/mathjax/tex-svg.js'
    exporter = HTMLExporter(template_name='lab', mathjax_url=mathjax)
    html, _ = exporter.from_notebook_node(book)
    math_config = r"""<script>window.MathJax={tex:{inlineMath:[['$','$'],['\\(','\\)']],displayMath:[['$$','$$'],['\\[','\\]']],processEscapes:true},svg:{fontCache:'local'},options:{skipHtmlTags:['script','noscript','style','textarea','pre','code']}};</script>"""
    html = html.replace('<head>', '<head>' + math_config, 1)
    html = re.sub(r'((?:src|href|poster)=")\.\./(图示|交互|视频)/', r'\1\2/', html)
    for folder in ('图示', '交互', '视频'):
        html = html.replace('../' + quote(folder) + '/', quote(folder) + '/')
    # 仅保留选定的公式脚本，移除导出模板附带的外部脚本。
    html = re.sub(r'<script\b[^>]*\bsrc="([^"]+)"[^>]*>\s*</script>',
                  lambda m: m.group(0) if m.group(1) == mathjax else '', html)
    (ROOT / '阅读预览.html').write_text(html, encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--preview', action='store_true')
    args = parser.parse_args()
    book, manifest = build()
    if args.preview:
        export_preview(book)
    print(json.dumps({'revision': REVISION, 'cells': len(book.cells),
                      'body_experiments': 4, 'frontier_experiments': 1,
                      'planned_resources': len(manifest['resources'])}, ensure_ascii=False))
