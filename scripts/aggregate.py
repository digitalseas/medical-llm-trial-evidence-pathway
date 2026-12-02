"""Validate semantic review decisions, preserve evidence, and compute descriptive tables.

No semantic classification is performed by this script. Decisions come from reviewed
batch files and explicitly documented root overrides; original inputs are read-only.
"""
import copy, hashlib, json
from collections import Counter
from pathlib import Path
from schema import validate,DISPLAY

O=Path(__file__).resolve().parent; T=O.parent; F=T.parent
FIELDS=[str(x) for x in range(1,33) if x != 12]+['task_work','specific_review']
SETS={'13','16','18'}
LEVELS=['RESEARCH_OR_SHADOW','LIVE_WITHOUT_JOINT_HEALTH_EARLIER','LIVE_JOINT_HEALTH_EARLIER','UNCLEAR']
def read(p): return json.loads(p.read_text())
def dump(n,x): (O/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def table(h,rs):
    def clean(x): return str(x).replace('|','/').replace('\n',' ')
    return '\n'.join(['| '+' | '.join(h)+' |','|'+'|'.join(['---']*len(h))+'|']+['| '+' | '.join(clean(x) for x in row)+' |' for row in rs])
def frac(n,d): return f'{n}/{d} ({n/d*100:.1f}%)' if d else 'NA'
def canonical(x):
    if isinstance(x,str): return dict(value=x,members=[],state=None)
    assert isinstance(x,dict), ('bad code',x)
    return dict(value=x.get('value'),members=sorted(x.get('members',[])),state=x.get('state'))
def code(r,k): return r['fields'][k].get('state') or r['fields'][k].get('value')
def members(r,k):
    c=r['fields'][k]
    return set(c['members']) if c['members'] else {c.get('state') or c.get('value')}
def known_live(r): return bool(members(r,'3') & {'CLINICIAN_REVIEW_OR_DECISION','DIRECT_RECIPIENT','AUTOMATED_ACTION'})
def yes(r,k): return code(r,k) in {'YES','PRESENT'}
protected=read(O/'INPUT_HASHES.json')
assert all(sha(Path(p))==h for p,h in protected.items()), 'Protected original changed'
base={r['nct_id']:r for r in read(T/'candidate_matrix/CANDIDATE_RECORDS_312.json')}
work={r['nct']:r for r in read(T/'human_work_split_2026_11_18/HUMAN_WORK_MEASUREMENT_312.json')}
index=read(F/'source_inventory/packet_evidence_index.json')
manifest={r['nct']:r for r in read(O/'READING_MANIFEST.json')}
raw=[]
for b in range(1,4):
    part=read(O/f'BATCH_{b}_REVIEW.json')
    expected=set(read(O/f'BATCH_{b}_IDS.json'))
    assert len(part)==104 and {r['nct'] for r in part}==expected, ('coverage',b,len(part))
    raw+=part
assert len({r['nct'] for r in raw})==312
overrides=read(O/'ROOT_OVERRIDES.json') if (O/'ROOT_OVERRIDES.json').exists() else []
by={r['nct']:r for r in raw}
for patch in overrides:
    r=by[patch['nct']]
    assert patch.get('reason'), ('override reason',patch)
    if 'field' in patch:
        r.setdefault('pre_root_fields',{})[patch['field']]=copy.deepcopy(r['fields'][patch['field']])
        r['fields'][patch['field']]=patch['new']
    if 'events' in patch:
        r['pre_root_events']=r.get('events',[]);r['events']=patch['events']
    r.setdefault('root_overrides',[]).append(patch)

rows=[];changes=[];checks=[];warnings=[];event_rows=[]
def evidence(n,lids):
    assert isinstance(lids,list) and lids, (n,'missing evidence')
    result=[]
    for lid in lids:
        assert lid in index[n], (n,'bad L-ID',lid)
        src=index[n][lid]
        result.append(dict(lid=lid,source_path=src['path'],quote=src['value']))
    return result
for r in sorted(raw,key=lambda x:x['nct']):
    n=r['nct'];m=manifest[n]
    assert set(r['fields'])==set(FIELDS), (n,'fields',set(FIELDS)-set(r['fields']),set(r['fields'])-set(FIELDS))
    assert r.get('read_scope'), (n,'missing reading declaration')
    assert r.get('source_packet_sha256')==m['sha256']==sha(Path(m['packet'])), (n,'hash')
    nr=dict(nct_id=n,standard_version='INCLUSIVE_INTERPRETATION_STANDARD_v1',
            review_note=r.get('review_note',''),read_scope=r['read_scope'],
            source_packet=m['packet'],source_packet_sha256=m['sha256'],
            source_limited=r.get('source_limited',False),fields={},events=[],
            root_overrides=r.get('root_overrides',[]))
    for k in FIELDS:
        v,reason,lids=r['fields'][k]
        assert validate(k,v), (n,k,'invalid label',v)
        assert reason, (n,k,'empty reason')
        c=canonical(v)
        if k in SETS:
            assert c['state'] in {'IDENTIFIED','NONE_IDENTIFIED','UNCLEAR','NA','NOT_REPORTED'}, (n,k,c)
            assert c['value'] is None, (n,k,c)
            if c['state']=='IDENTIFIED': assert c['members'],(n,k,'empty identified set')
        else:
            assert c['value'] and c['state'] is None,(n,k,c)
        if k in {'task_work','specific_review'}:
            assert c['value'] in {'PRESENT','NOT_IDENTIFIED','UNCLEAR'}, (n,k,c)
            old=canonical(work[n][k]['status']);oldreason=work[n][k]['reason'];name=k
        else:
            old=canonical(base[n]['fields'][k]);oldreason=base[n]['fields'][k]['short_reason'];name=base[n]['fields'][k]['field_name']
        ev=evidence(n,lids)
        changed=c!=old
        nr['fields'][k]=dict(**c,field_name=name,short_reason=reason,evidence=ev,
             display_name=DISPLAY[k],
             previous_code=old,previous_reason=oldreason,changed=changed)
        checks.append(dict(nct=n,field=k,evidence_lids=lids,changed=changed))
        if changed: changes.append(dict(nct=n,field=k,field_name=name,old=old,new=c,old_reason=oldreason,new_reason=reason,evidence=ev))
    for event in r.get('events',[]):
        e=copy.deepcopy(event);e['nct']=n;e['evidence']=evidence(n,e['lids'])
        for key in ['definition','detection','severity','timing','denominator']:
            assert key in e, (n,e.get('id'),key)
            e[key+'_evidence']=evidence(n,e[key][1])
        e['complete_five_elements']=(e['definition'][0]=='EXPLICIT'
            and e['detection'][0] not in [None,'NOT_REPORTED','UNCLEAR','NA']
            and e['severity'][0]=='YES' and e['timing'][0]=='YES'
            and e['denominator'][0] in {'EXPLICIT','DERIVABLE'})
        nr['events'].append(e);event_rows.append(e)
    es=code(nr,'13')
    if es=='IDENTIFIED':
        assert nr['events'],(n,'identified but missing event support')
        domains={e['domain'] for e in nr['events']}
        assert domains==members(nr,'13'),(n,'event support domains',domains,members(nr,'13'))
    if es in {'NONE_IDENTIFIED','NA'}:
        assert not nr['events'],(n,'no events but event rows')
        if code(nr,'14')!='NONE_IDENTIFIED' or any(code(nr,k)!='NA' for k in ['15','16','17','18','19','20']):
            warnings.append(dict(nct=n,type='event_dependency',reason='No event but downstream fields not NA/NONE_IDENTIFIED'))
    if code(nr,'8')=='LIVE_JOINT_HEALTH_EARLIER' and (not known_live(nr) or code(nr,'9')!='HEALTH_AND_DISTINCT_EARLIER_STAGE'):
        warnings.append(dict(nct=n,type='joint_dependency',reason='Joint live level lacks matching pathway/construct code'))
    if code(nr,'8')=='RESEARCH_OR_SHADOW' and known_live(nr):
        warnings.append(dict(nct=n,type='setting_dependency',reason='Research level has live pathway'))
    if any(yes(nr,k) for k in ['task_work','specific_review']) and code(nr,'9') in {'OUTPUT_ONLY','HEALTH_ONLY','NO_QUALIFYING_OUTCOME'}:
        warnings.append(dict(nct=n,type='work_pathway',reason='Measured human work but no human response/action stage'))
    if 'HUMAN_INTERCEPTION' in members(nr,'13') and not yes(nr,'specific_review'):
        warnings.append(dict(nct=n,type='interception_work',reason='Human correction observation needs checking against specific review measurement'))
    rows.append(nr)

def count(rs):
    comp=[r for r in rs if code(r,'5') not in {'NO_CONCURRENT_COMPARATOR','UNCLEAR'}]
    event=[r for r in rs if code(r,'13')=='IDENTIFIED']
    joint=[r for r in rs if code(r,'8')=='LIVE_JOINT_HEALTH_EARLIER']
    return dict(N=len(rs),live=sum(known_live(r) for r in rs),
        field_counts={k:dict(Counter(code(r,k) for r in rs)) for k in FIELDS},
        field_member_counts={k:dict(Counter(x for r in rs for x in members(r,k))) for k in ['1','2','3','4','5','7','11','13','16','18']},
        named_model=sum(code(r,'10') in {'FAMILY_OR_PRODUCT_ONLY','FIXED_VERSION_OR_BUILD','MULTIPLE_VERSIONS_TRACKED'} for r in rs),
        fixed_build=sum(code(r,'10')=='FIXED_VERSION_OR_BUILD' for r in rs),
        actual_use_measurement=sum(bool(members(r,'11') & {'OBJECTIVE_USE','SELF_REPORTED_USE','USE_MEASURED_METHOD_UNSPECIFIED'}) for r in rs),
        objective_use=sum('OBJECTIVE_USE' in members(r,'11') for r in rs),
        objective_or_bounded=sum(bool(members(r,'11') & {'OBJECTIVE_USE','BOUNDED_EXPOSURE'}) for r in rs),
        task_work=sum(yes(r,'task_work') for r in rs),specific_review=sum(yes(r,'specific_review') for r in rs),
        work_both=sum(yes(r,'task_work') and yes(r,'specific_review') for r in rs),
        work_any=sum(yes(r,'task_work') or yes(r,'specific_review') for r in rs),
        event_trials=len(event),event_domains=dict(Counter(x for r in event for x in members(r,'13'))),
        event_five_complete_any=sum(any(e['complete_five_elements'] for e in r['events']) for r in event),
        event_five_complete_all=sum(bool(r['events']) and all(e['complete_five_elements'] for e in r['events']) for r in event),
        event_severity=sum(code(r,'17')=='YES' for r in event),
        joint_health=len(joint),joint_service=sum(code(r,'4')=='LLM_ENABLED_SERVICE_OR_SYSTEM' for r in joint),
        comparative=dict(N=len(comp),relevant=sum(code(r,'6')=='RELEVANT' for r in comp),
            relevance=dict(Counter(code(r,'6') for r in comp)),contribution=dict(Counter(code(r,'7') for r in comp))),
        any_access=sum(any(yes(r,k) for k in ['29','30','31','32']) for r in rs),
        patient_response_any=sum(any(yes(r,str(k)) for k in range(21,29)) for r in rs),
        unclear_cells=sum(code(r,k)=='UNCLEAR' for r in rs for k in FIELDS),
        trials_any_unclear=sum(any(code(r,k)=='UNCLEAR' for k in FIELDS) for r in rs))

groups={'ALL':rows,**{lv:[r for r in rows if code(r,'8')==lv] for lv in LEVELS},
        'PURE_DIRECT_RECIPIENT':[r for r in rows if code(r,'3')=='DIRECT_RECIPIENT'],
        'ANY_DIRECT_RECIPIENT':[r for r in rows if 'DIRECT_RECIPIENT' in members(r,'3')]}
stats={k:count(rs) for k,rs in groups.items()}
six_source=O.parents[4]/'studies/HAPR-2026-005_llm_trial_registry_landscape/revision_jcts_2026_11_07/sensitivity_six_2026_11_12/six_semantic_decisions.json'
six_ids={r['nct'] for r in read(six_source)}
assert len(six_ids)==6 and six_ids<=set(base)
original306=[r for r in rows if r['nct_id'] not in six_ids]
assert len(original306)==306
sens_groups={'ALL':original306,**{lv:[r for r in original306 if code(r,'8')==lv] for lv in LEVELS},
             'PURE_DIRECT_RECIPIENT':[r for r in original306 if code(r,'3')=='DIRECT_RECIPIENT']}
sens_stats={g:count(rs) for g,rs in sens_groups.items()}
sens=[]
for group,keys in [('ALL',['live','joint_health','named_model','actual_use_measurement','objective_or_bounded','task_work','specific_review','event_trials','any_access']),
                   ('LIVE_JOINT_HEALTH_EARLIER',['joint_service','named_model','actual_use_measurement','objective_or_bounded','task_work','specific_review','event_trials']),
                   ('PURE_DIRECT_RECIPIENT',['any_access','patient_response_any'])]:
    for key in keys:
        a=sens_stats[group];b=stats[group]
        sens.append(dict(group=group,metric=key,n306=a[key],d306=a['N'],n312=b[key],d312=b['N'],
                         percentage_point_change=100*b[key]/b['N']-100*a[key]/a['N'] if a['N'] and b['N'] else None))
dump('SENSITIVITY_306_CURRENT_DEFINITIONS.json',dict(excluded_six=sorted(six_ids),source=str(six_source),source_sha256=sha(six_source),comparisons=sens))
(O/'SENSITIVITY_306_CURRENT_DEFINITIONS.md').write_text('# 原306条子集的既有敏感性对照更新\n\n两队列均采用本轮同一宽容标准。仅更新既有306/312对照，不是两独立样本检验。原稿29项旧口径中的条件人工审核比例等已被新维度替代，因此本表列出当前定义下18项主要比例，不能沿用旧版“29项最大1.47个百分点”的表述。\n\n'+table(['群体/指标','306子集','312主队列','差值（百分点）'],[[f"{r['group']} / {r['metric']}",frac(r['n306'],r['d306']),frac(r['n312'],r['d312']),f"{r['percentage_point_change']:+.2f}" if r['percentage_point_change'] is not None else 'NA'] for r in sens])+'\n')
previous=[]
for n,b in sorted(base.items()):
    fields={k:canonical(b['fields'][k]) for k in FIELDS if k not in {'task_work','specific_review'}}
    for k in ['task_work','specific_review']: fields[k]=canonical(work[n][k]['status'])
    previous.append(dict(nct_id=n,fields=fields,events=[]))
oldstats=count(previous)
delta=[]
for key in ['live','named_model','fixed_build','actual_use_measurement','objective_use','objective_or_bounded','task_work','specific_review','work_both','work_any','event_trials','event_severity','joint_health','joint_service','any_access','patient_response_any','unclear_cells','trials_any_unclear']:
    delta.append(dict(metric=key,previous=oldstats[key],updated=stats['ALL'][key],delta=stats['ALL'][key]-oldstats[key]))

dump('REVIEWED_RECORDS_312.json',rows)
dump('CELL_CHANGES_WITH_EVIDENCE.json',changes)
dump('EVENT_SUPPORT.json',event_rows)
dump('UPDATED_STATISTICS.json',stats)
dump('PREVIOUS_STATISTICS_SAME_SCOPE.json',oldstats)
dump('HEADLINE_CHANGES.json',delta)
dump('CROSS_FIELD_CHECKS.json',warnings)
dump('VALIDATION.json',dict(N=312,reviewed_fields=len(FIELDS),reviewed_cells=len(checks),
     changed_cells=len(changes),changed_trials=len({c['nct'] for c in changes}),
     fields_changed=dict(Counter(c['field'] for c in changes)),
     source_evidence_links=sum(len(c['evidence_lids']) for c in checks),
     packet_hashes_verified=312,protected_files_verified=len(protected),
     logical_flags=len(warnings),all_originals_unchanged=all(sha(Path(p))==h for p,h in protected.items())))

head=['# 宽容标准全312条复核统计','',
      '本轮为统一定义下的语义复核，含原阳性、阴性和不清。原文按冻结L-ID完整保留。原主编码与Word未修改。数字变化包含定义/解释的变化，不能全部称为原始编码错误。','',
      '## 与复核前候选矩阵＋人工工作v1比较','',table(['指标','复核前','复核后','变化'],[[r['metric'],r['previous'],r['updated'],r['delta']] for r in delta]),'',
      '## Table 1 所需交叉分布','',table(['推断单位']+LEVELS,[[claim]+[sum(code(r,'4')==claim for r in groups[l]) for l in LEVELS] for claim in sorted({code(r,'4') for r in rows})]),'',
      '## Table 2 同分母覆盖','',
      '各列完整评价组作为分母。实际使用测量与有界暴露是不同指标；测量计划不等于已获得结果。','',
      table(['指标','全部312']+LEVELS,[[key]+[frac(stats[g][key],stats[g]['N']) for g in ['ALL']+LEVELS] for key in ['named_model','fixed_build','actual_use_measurement','objective_use','objective_or_bounded','task_work','specific_review','event_trials','event_severity','event_five_complete_any']]),'',
      '## 比较设计','',json.dumps(stats['ALL']['comparative'],ensure_ascii=False,indent=2),'',
      '## 事件类型（同一试验可多类）','',table(['类型','n/312'],[[k,frac(v,312)] for k,v in sorted(stats['ALL']['event_domains'].items())]),'',
      '## 各字段完整分布','']
for k in FIELDS:
    head += [f'### {k} {DISPLAY[k]}','',table(['分类','n/312'],[[v,frac(c,312)] for v,c in sorted(stats['ALL']['field_counts'][k].items())]),'']
(O/'UPDATED_TABLES_ZH.md').write_text('\n'.join(head)+'\n')
cl=['# 全部变动及证据','',f'{len(changes)}个字段变动；此数为定义复核后的差异数，不是错误率。','']
for r in rows:
    dif=[c for c in changes if c['nct']==r['nct_id']]
    if not dif: continue
    cl += [f'## {r["nct_id"]}','',r['review_note'],'']
    for c in dif:
        cl += [f'### {c["field"]} {c["field_name"]}','',f'旧：`{json.dumps(c["old"],ensure_ascii=False)}`',f'新：`{json.dumps(c["new"],ensure_ascii=False)}`','',f'理由：{c["new_reason"]}','']
        for e in c['evidence']: cl += [f'- {e["lid"]} `{e["source_path"]}`',f'  > {str(e["quote"]).replace(chr(10), chr(10)+"  > ")}','']
(O/'CHANGES_WITH_SOURCE_TEXT.md').write_text('\n'.join(cl)+'\n')
print(json.dumps(dict(validation=read(O/'VALIDATION.json'),headline_changes=delta),ensure_ascii=False,indent=2))
