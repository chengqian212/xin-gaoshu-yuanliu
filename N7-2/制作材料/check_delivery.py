"""Check package structure and references; this is not mathematical or UI validation."""
import argparse
import ast
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

FIELDS = ['问题 ID','轨道与级别','标题','相关教材位置','前置建议','判分方式','参考解法','资源','来源与更新时间','状态','过程文档要求']
CONTENT_COMPONENTS = ('opening', 'story', 'thought_experiment', 'prediction',
                      'core_calculation', 'loophole', 'modern_comparison',
                      'explanation', 'completion', 'frontier_cards')


def contains_id(text, value):
    return bool(re.search(r'(?<![A-Za-z0-9_-])' + re.escape(value) + r'(?![A-Za-z0-9_-])', text))


def body_cell_ids(nb):
    """Use actual notebook order, not manifest labels, to separate frontier cards."""
    result = set()
    for cell in nb['cells']:
        if not isinstance(cell, dict):
            continue
        source = ''.join(cell.get('source', []))
        if cell.get('cell_type') == 'markdown' and re.search(
                r'^##\s+前沿问题卡\s*$', source, re.M):
            break
        result.add(cell.get('id'))
    return result


def check_learning_design(nb, manifest, unit_number):
    """Mechanical coverage only; task value and actual execution require review."""
    errors = []
    cells = {c.get('id'): c for c in nb['cells'] if isinstance(c, dict)}
    order = {c.get('id'): i for i, c in enumerate(nb['cells']) if isinstance(c, dict)}
    def source(cid):
        return ''.join(cells.get(cid, {}).get('source', []))
    def locations(value, kind):
        return (isinstance(value, list) and bool(value)
                and all(isinstance(cid, str) and cells.get(cid, {}).get('cell_type') == kind
                        and source(cid).strip() for cid in value)
                and len(value) == len(set(value)))
    design = manifest.get('learning_design', {})
    if not isinstance(design, dict):
        design = {}
    experiments = design.get('experiments', [])
    steps = design.get('steps', [])
    if not isinstance(experiments, list):
        experiments = []
    valid = set()
    main_valid = set()
    body_ids = body_cell_ids(nb)
    used_code = set()
    for experiment in experiments:
        if not isinstance(experiment, dict):
            errors.append('实验记录须为对象')
            continue
        eid = experiment.get('id')
        code = experiment.get('code_cells')
        task = experiment.get('task_cells')
        if (not isinstance(eid, str) or not eid.strip() or eid in valid
                or not locations(code, 'code') or not locations(task, 'markdown')):
            errors.append(f'实验{eid}: ID须唯一，题面/代码须为实际非空单元格')
            continue
        if used_code.intersection(code):
            errors.append(f'实验{eid}: 不得重复使用计算格凑实验数')
            continue
        valid.add(eid)
        used_code.update(code)
        location_ids = set(code + task)
        if location_ids <= body_ids:
            main_valid.add(eid)
        elif location_ids.intersection(body_ids):
            errors.append(f'实验{eid}: 正文与前沿题面/代码跨范围，须明确实际归属')
    # 本单元R2适用用户明确授权的每部分一个实验；不修改项目公共检查器。
    requirements = manifest.get('requirements', {})
    user_count = requirements.get('body_experiment_count')
    user_override = (type(user_count) is int and user_count == 6
                     and requirements.get('experiment_count_authority', '').startswith('用户本轮明确要求'))
    if user_override:
        if len(main_valid) != user_count:
            errors.append(f'本轮用户指定正文6个关键实验，实际为{len(main_valid)}')
    elif not 9 <= len(main_valid) <= 11:
        errors.append(f'正文独立代码实验须为9—11个: {len(main_valid)}；前沿卡/准备/加载/统计不抵配额，教学有效性另审')
    covered = set()
    assigned = set()
    step_ids = set()
    if not isinstance(steps, list) or not steps:
        errors.append('learning_design.steps须列出全部实质教学环节及实验覆盖')
        steps = []
    for step in steps:
        if not isinstance(step, dict):
            errors.append('教学环节须为对象')
            continue
        sid = step.get('id')
        ids = step.get('cell_ids')
        eids = step.get('experiment_ids')
        if user_override and (not isinstance(eids, list) or len(eids) != 1):
            errors.append(f'教学环节{sid}: 本轮每部分恰留一个实验')
        if (not isinstance(sid, str) or not sid.strip() or sid in step_ids
                or not locations(ids, 'markdown')):
            errors.append(f'教学环节{sid}: ID须唯一且正文定位须有效')
            continue
        step_ids.add(sid)
        covered.update(ids)
        if (not isinstance(eids, list) or not eids
                or not all(isinstance(eid, str) and eid in main_valid for eid in eids)):
            errors.append(f'教学环节{sid}: 缺少有效代码实验覆盖')
        else:
            assigned.update(eids)
    if user_override and len(step_ids) != 6:
        errors.append('本轮须有六个正文部分')
    if main_valid - assigned:
        errors.append('代码实验未归入教学环节: ' + ', '.join(sorted(main_valid - assigned)))
    components = manifest.get('components', {})
    if isinstance(components, dict):
        for name in ('story', 'thought_experiment', 'prediction', 'loophole',
                     'modern_comparison', 'core_calculation', 'explanation'):
            ids = components.get(name, [])
            if not isinstance(ids, list):
                continue
            for cid in ids:
                # Components may also locate code; only narrative cells define steps.
                if isinstance(cid, str) and cells.get(cid, {}).get('cell_type') == 'markdown' and cid not in covered:
                    errors.append(f'教学组成{name}/{cid}未纳入环节覆盖')
    headings = [cid for cid, c in cells.items() if c.get('cell_type') == 'markdown'
                and re.search(r'^##\s+前沿问题卡\s*$', source(cid), re.M)]
    references = [order[cid] for cid, c in cells.items() if c.get('cell_type') == 'markdown'
                  and re.search(r'^#{1,6}\s+(?:参考文献|阅读来源|参考资料)\s*$', source(cid), re.M)]
    if len(headings) != 1:
        errors.append('须有唯一明确的二级栏目标题: 前沿问题卡')
    if not references:
        errors.append('缺少可定位的参考文献/阅读来源/参考资料标题')
    frontier = components.get('frontier_cards', []) if isinstance(components, dict) else []
    if not isinstance(frontier, list):
        frontier = []
    card_cells = []
    for suffix in ('P1', 'P2', 'P3'):
        pid = f'{unit_number}-{suffix}' if unit_number else suffix
        found = [cid for cid in frontier if isinstance(cid, str)
                 and cells.get(cid, {}).get('cell_type') == 'markdown'
                 and re.search(r'^###\s+前沿问题卡\s+' + re.escape(suffix) + r'(?![0-9])', source(cid), re.M)
                 and contains_id(source(cid), pid)]
        if len(found) != 1:
            errors.append(f'前沿问题卡{suffix}: 须有独立正文格、明确卡片标题及本单元完整题号')
            continue
        cid = found[0]
        card_cells.append(cid)
        if len(headings) == 1 and references and not order[headings[0]] < order[cid] < min(references):
            errors.append(f'前沿问题卡{suffix}: 须位于栏目标题之后、参考文献之前')
    if len(set(card_cells)) != len(card_cells):
        errors.append('三张前沿卡不能共用概览格冒充独立正文')
    return errors


def validate_problem(q):
    """Return schema errors; object member order has no semantic meaning."""
    if not isinstance(q, dict):
        return ['条目须为对象']
    errors = []
    missing = [key for key in FIELDS if key not in q]
    if missing:
        errors.append('缺必填字段: ' + '、'.join(missing))
    invalid = [key for key in FIELDS if key in q and not isinstance(q[key], str)]
    if invalid:
        errors.append('必填字段须为字符串: ' + '、'.join(invalid))
    unknown = set(q) - set(FIELDS) - {'来源定位'}
    if unknown:
        errors.append('未知字段: ' + '、'.join(sorted(unknown)))
    if '来源定位' in q:
        refs = q['来源定位']
        if not isinstance(refs, list):
            errors.append('来源定位须为数组')
        else:
            for i, ref in enumerate(refs):
                if not isinstance(ref, dict):
                    errors.append(f'来源定位[{i}]须为对象')
                    continue
                targets = [key for key in ('path', 'url') if key in ref]
                if len(targets) != 1 or not isinstance(ref[targets[0]], str) or not ref[targets[0]].strip():
                    errors.append(f'来源定位[{i}]须提供一个非空path或url')
                if 'locator' in ref and not isinstance(ref['locator'], dict):
                    errors.append(f'来源定位[{i}].locator须为对象')
                if 'supports' in ref and not isinstance(ref['supports'], str):
                    errors.append(f'来源定位[{i}].supports须为字符串')
    return errors

def check(root, stage):
    root = Path(root).resolve(); errors = []; warnings = []
    def result():
        return {'scope': '结构、组成定位与本地引用；不判定教学、数学或真实前端验收',
                'structure_status': 'failed' if errors else 'passed',
                'acceptance_status': 'not_evaluated',
                'pending_reviews': ['数学与史实', '教学有效性及组成内容', '全文各部分/前沿各问题开头配图覆盖与解释有效性', '真实运行与前端', '版本及验收证据有效性'],
                'errors': errors, 'warnings': warnings}
    def fail(message): errors.append(message)
    def read(path):
        try: return json.loads(path.read_text(encoding='utf-8'))
        except (OSError, ValueError) as exc: fail(f'{path.name}: {exc}'); return None
    # 本单元按用户明确要求采用GitHub链接；仍核随包原始文件，远端另验。
    reference_manifest=read(root/'素材清单.json') or {}
    github_mode=reference_manifest.get('reference_mode')=='github'
    remote_map={r.get('url'):r.get('path') for r in reference_manifest.get('resources',[])
                if isinstance(r,dict) and r.get('url')}
    def target(base, value, must_exist=True):
        if not isinstance(value,str) or not value: fail('引用路径为空'); return None
        u=urlsplit(value)
        if u.scheme=='https' and github_mode and value in remote_map:
            allowed=('https://raw.githubusercontent.com/chengqian212/xin-gaoshu-yuanliu/main/N7-2/',
                     'https://chengqian212.github.io/xin-gaoshu-yuanliu/N7-2/')
            if not value.startswith(allowed):fail(f'远端资源不在授权单元: {value}');return None
            value=remote_map[value]
            base=root/'notebook'
            u=urlsplit(value)
        if u.scheme or u.netloc or value.startswith(('/', '\\')) or re.match(r'^[A-Za-z]:',value):
            fail(f'资源应使用相对路径: {value}'); return None
        p=(base/unquote(u.path)).resolve()
        if p.suffix.lower() in ('.svg','.jpg','.jpeg','.gif','.webp','.bmp','.tif','.tiff','.avif'):
            fail(f'交付图片须转换为PNG: {value}')
        if not p.is_relative_to(root): fail(f'引用超出完整包: {value}'); return None
        if must_exist and (not p.is_file() or p.stat().st_size==0): fail(f'资源缺失或为空: {value}')
        return p
    files=list((root/'notebook').glob('*.ipynb'))+list((root/'notebooks').glob('*.ipynb'))
    if len(files)!=1:
        fail('notebook/ 或 notebooks/ 应含唯一学生版 ipynb')
        return result()
    p=files[0]
    if not re.fullmatch(r'N[0-9]+-[0-9]+_.+',root.name):fail('单元文件夹命名应为 N章-单元_正式单元名')
    elif p.stem!=root.name:fail('Notebook 与单元文件夹应采用相同基名')
    nb=read(p)
    if not isinstance(nb,dict) or not isinstance(nb.get('cells'),list):
        fail('Notebook cells 结构错误')
        return result()
    ids=[];sources={}
    for i,c in enumerate(nb['cells']):
        if not isinstance(c, dict):
            fail(f'cell-{i}: 单元格须为对象')
            continue
        cid=c.get('id',f'cell-{i}');ids.append(cid)
        if not isinstance(cid, str) or not cid.strip():
            fail(f'cell-{i}: 单元格 ID 须为非空字符串')
            ids.pop()
            continue
        s=c.get('source','');s=''.join(s) if isinstance(s,list) else s;sources[cid]=s
        if c.get('attachments'):fail(f'{cid}: 图片等资源须使用独立文件相对引用，不能作为Notebook附件')
        if re.search(r'<iframe\b|\bsrcdoc\s*=|data:(?:image|video|text/html)|\bHTML_SOURCE\s*=',s,re.I):
            fail(f'{cid}: 资源本体不得内置Notebook，请使用普通相对引用')
        if c.get('cell_type')=='code':
            try:
                tree=ast.parse(s)
                for node in ast.walk(tree):
                    if isinstance(node,ast.Call):
                        name=node.func.id if isinstance(node.func,ast.Name) else getattr(node.func,'attr','')
                        if name=='Video':
                            if any(k.arg=='embed' and isinstance(k.value,ast.Constant) and k.value.value is True for k in node.keywords):
                                fail(f'{cid}: Video须采用embed=False引用本地视频')
                            if node.args and isinstance(node.args[0],ast.Constant) and isinstance(node.args[0].value,str):target(p.parent,node.args[0].value)
            
            except SyntaxError: warnings.append(f'{cid}: 非纯 Python 语法，请在目标内核验证')
        for v in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',s):target(p.parent,v)
        for v in re.findall(r'(?:src|poster)\s*=\s*[\'"]([^\'"]+)',s):target(p.parent,v)
        if c.get('cell_type')=='markdown':
            for value in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)',s):
                # External papers/readings are not bundled teaching resources;
                # resource records are validated independently below.
                if urlsplit(value).scheme or urlsplit(value).netloc:continue
                if urlsplit(value).path.lower().endswith(('.html','.htm','.mp4','.webm')):target(p.parent,value)
    if len(set(ids))!=len(ids):fail('单元格 ID 重复')
    problems=read(root/'问题轨道/problems.json');problem_ids=[]
    if not isinstance(problems,list):fail('problems.json 应为数组')
    else:
        for i,q in enumerate(problems):
            schema_errors = validate_problem(q)
            if schema_errors:
                for message in schema_errors: fail(f'问题 {i}: {message}')
                continue
            pid=q['问题 ID'];problem_ids.append(pid)
            if not pid or not any(contains_id(s, pid) for s in sources.values()):fail(f'问题 ID 未出现在 Notebook: {pid}')
            if stage == 'final':
                location = q['相关教材位置']
                located = [cid for cid, source in sources.items()
                           if contains_id(source, pid) and contains_id(location, cid) and source.strip()]
                if p.relative_to(root).as_posix() not in location or not located:
                    fail(f'{pid}: 相关教材位置须含实际Notebook相对路径和包含该题的cell_id')
        if len(problem_ids)!=len(set(problem_ids)):fail('问题 ID 重复')
    manifest=read(root/'素材清单.json')
    if not isinstance(manifest,dict) or not isinstance(manifest.get('resources'),list):
        fail('素材清单应包含 resources 数组')
        return result()
    if manifest.get('notebook')!=p.relative_to(root).as_posix():fail('素材清单 notebook 路径与实际文件不同')
    mids=[]
    for r in manifest['resources']:
        if not isinstance(r,dict):fail('素材记录应为对象');continue
        rid=r.get('id')
        if not isinstance(rid,str) or not rid:
            fail('素材 ID 须为非空字符串')
            continue
        mids.append(rid)
        if r.get('type') not in ('video','interactive','game','image'):fail(f'{rid}: 素材类型无效')
        final=stage=='final' and r.get('required',True)
        produced=r.get('status') in ('produced','embedded','verified')
        if r.get('storage','file')!='file':fail(f'{rid}: 资源须使用 storage=file 和普通相对路径')
        file=target(p.parent,r.get('path'),must_exist=produced or final)
        if final:
            if r.get('status')!='verified':fail(f'{rid}: 尚未制作并验收')
            if r.get('checks',{}).get('functional') is not True or r.get('checks',{}).get('frontend') is not True or not r.get('evidence'):fail(f'{rid}: 功能与前端实测证据不足')
        if produced or final:
            cid=r.get('cell_id');source=sources.get(cid,'')
            reference=r.get('url') if github_mode else r.get('path')
            if not source or not reference or reference not in source:fail(f'{rid}: 对应单元格缺少实际资源引用')
        for pid in r.get('problem_ids',[]):
            if pid not in problem_ids:fail(f'{rid}: 观察题未登记 {pid}')
        if file and file.is_file() and file.suffix.lower() in ('.html','.htm'):
            text=file.read_text(encoding='utf-8')
            for v in re.findall(r'(?:src|href)\s*=\s*[\'"]([^\'"]+)',text):
                if v.startswith('#'):continue
                if urlsplit(v).scheme or v.startswith('//'):warnings.append(f'{rid}: 请核对外部依赖 {v}')
                else:target(file.parent,v)
        if r.get('type')=='image' and file:
            if file.suffix.lower()!='.png':fail(f'{rid}: 图片必须使用PNG扩展名')
            if file.is_file():
                with file.open('rb') as stream:
                    if stream.read(8)!=b'\x89PNG\r\n\x1a\n':fail(f'{rid}: 图片不是实际PNG格式')
    if len(mids)!=len(set(mids)):fail('素材 ID 重复')
    if stage == 'final':
        record = root/'制作材料/单元记录.md'
        if not record.is_file() or not record.read_text(encoding='utf-8-sig').strip():
            fail('缺少非空的唯一进度入口: 制作材料/单元记录.md')
        if not problems:
            fail('最终交付的问题登记不能为空')
        for kind in ('E', 'Y', 'C', 'Q', 'J'):
            if not any(re.fullmatch(r'[0-9]+-[0-9]+-' + kind + r'[0-9]+', pid) for pid in problem_ids):
                fail(f'缺少必备题型登记: {kind}')
        unit_match = re.match(r'N([0-9]+-[0-9]+)_', root.name)
        if unit_match:
            for suffix in ('P1', 'P2', 'P3'):
                if f'{unit_match[1]}-{suffix}' not in problem_ids:
                    fail(f'缺少本单元前沿问题登记: {suffix}')
        components = manifest.get('components')
        if not isinstance(components, dict):
            fail('素材清单缺少components组成定位对象')
            components = {}
        for name in CONTENT_COMPONENTS:
            locations = components.get(name)
            if not isinstance(locations, list) or not locations:
                fail(f'缺少必备组成定位: components.{name}')
                continue
            for cid in locations:
                if not isinstance(cid, str) or not sources.get(cid, '').strip():
                    fail(f'components.{name}: cell_id不存在或内容为空: {cid}')
        resources = [r for r in manifest['resources'] if isinstance(r, dict)]
        body_ids = body_cell_ids(nb)
        # Shared media still count in the body even if its primary cell is a card.
        def used_in_body(resource):
            path = resource.get('path')
            return resource.get('cell_id') in body_ids or (
                isinstance(path, str) and bool(path) and any(
                    path in sources.get(cid, '') for cid in body_ids))
        body_resources = [r for r in resources if used_in_body(r)]
        for role, kind, minimum, maximum in (
                ('genealogy', 'image', 1, 1),
                ('entry_model', 'interactive', 1, 1),
                ('deep_model', 'interactive', 1, 2)):
            role_resources = resources if role == 'genealogy' else body_resources
            selected = [r for r in role_resources if r.get('role') == role]
            if not minimum <= len(selected) <= maximum:
                fail(f'必备资源角色{role}数量须为{minimum}—{maximum}')
            for r in selected:
                if r.get('type') != kind or r.get('required', True) is not True:
                    fail(f'{r.get("id")}: 必备角色{role}须为{kind}且required=true')
        requirements = manifest.get('requirements', {})
        video_count = requirements.get('video_count') if isinstance(requirements, dict) else None
        if type(video_count) is not int or video_count != 1:
            fail('requirements.video_count须为1，表示正文可视化视频数量')
        def unique_files(kind):
            return {(p.parent / unquote(urlsplit(r['path']).path)).resolve()
                    for r in body_resources if r.get('type') in kind
                    and isinstance(r.get('path'), str) and r['path']}
        html_count = len(unique_files(('interactive', 'game')))
        if not 2 <= html_count <= 3:
            fail(f'正文独立HTML页面须为2—3个: {html_count}')
        if len(unique_files(('video',))) != 1:
            fail('正文须有1个独立可视化视频文件，前沿卡专用视频不抵配额')
        for r in body_resources:
            if r.get('type') in ('video', 'interactive', 'game') and r.get('required', True) is not True:
                fail(f'{r.get("id")}: 正文配额内素材须required=true，不能以可选标记规避验收')
        errors.extend(check_learning_design(nb, manifest, unit_match[1] if unit_match else None))
    warnings.append('此结果仅验证结构与引用；数学、真实运行和前端实测须人工或 Agent 按证据复核。')
    return result()

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('root');parser.add_argument('--stage',choices=['draft','final'],default='final');args=parser.parse_args()
    result=check(args.root,args.stage);print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(bool(result['errors']))
