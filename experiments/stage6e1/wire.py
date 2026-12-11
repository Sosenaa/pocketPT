"""Closed documented JSON Schema subset, including nested disjoint anyOf."""
from copy import deepcopy
import json
from experiments.stage6d.contracts import SandboxError,obj,array,enum,text,canonical

def schema(domain):
    sessions={}
    for day,purposes in domain.purposes.items():
        normal=obj({'purpose':enum(purposes),'rationale':text(200)})
        sessions[day]={'anyOf':[normal,obj({'special_option_id':enum(domain.special[day]),'rationale':text(200)})]} if domain.special[day] else normal
    fields={'version':{'type':'integer','enum':[3]},'sessions':obj(sessions),'exercise_preferences':array(obj({'option_id':enum(domain.exercise_options),'rank':{'type':'integer','minimum':-3,'maximum':3}}),len(domain.exercise_options)),'preferred_families':array(enum(domain.families),len(domain.families)),'preference_rationale':text(300),'weekly_rationale':text(400)}
    if domain.review_categories:fields['review_requests']=array(obj({'category':enum(domain.review_categories),'rationale':text(240)}),len(domain.review_categories))
    return obj(fields)

def check(value,s,path='$'):
    if set(s)-{'anyOf','type','properties','required','additionalProperties','items','enum','minimum','maximum','maxItems','maxLength'}:raise SandboxError('schema_error','Unknown schema keyword at '+path)
    if 'anyOf' in s:
        matched=0
        for branch in s['anyOf']:
            try:check(value,branch,path);matched+=1
            except SandboxError as e:
                if e.code=='schema_error':raise
        if matched!=1:raise SandboxError('invalid_response','No unique permitted variant at '+path)
        return
    kind=s['type']
    if kind=='object':
        if s.get('additionalProperties') is not False or set(s['required'])!=set(s['properties']):raise SandboxError('schema_error','Closed all-required object needed.')
        if not isinstance(value,dict) or set(value)!=set(s['properties']):raise SandboxError('invalid_response','Unexpected/missing fields at '+path)
        for k,child in s['properties'].items():check(value[k],child,path+'.'+k)
    elif kind=='array':
        if not isinstance(value,list) or len(value)>s['maxItems']:raise SandboxError('invalid_response','Array outside permitted domain at '+path)
        for i,v in enumerate(value):check(v,s['items'],path+f'[{i}]')
    elif kind=='string':
        if not isinstance(value,str) or len(value)>s.get('maxLength',10000):raise SandboxError('invalid_response','Invalid string at '+path)
    elif kind=='integer':
        if type(value) is not int or not s.get('minimum',value)<=value<=s.get('maximum',value):raise SandboxError('invalid_response','Invalid ordinal/version at '+path)
    else:raise SandboxError('schema_error','Unsupported type at '+path)
    if 'enum' in s and value not in s['enum']:raise SandboxError('invalid_response','Unsupported choice at '+path)

def parse(raw,s):
    def pairs(rows):
        d={}
        for k,v in rows:
            if k in d:raise SandboxError('invalid_response','Duplicate JSON key '+k)
            d[k]=v
        return d
    def nonfinite(_):raise SandboxError('invalid_response','Non-finite JSON value.')
    try:value=json.loads(raw,object_pairs_hook=pairs,parse_constant=nonfinite) if isinstance(raw,str) else deepcopy(raw);canonical(value)
    except (ValueError,TypeError,OverflowError) as e:
        if isinstance(e,SandboxError):raise
        raise SandboxError('invalid_response','Malformed JSON response.') from e
    check(value,s);return value

def metrics(s):
    result={'properties':0,'enum_values':0,'name_enum_characters':0,'maximum_depth':0,'closed_objects':0,'anyof_variants':0}
    def visit(v,depth):
        result['maximum_depth']=max(result['maximum_depth'],depth);result['enum_values']+=len(v.get('enum',[]));result['name_enum_characters']+=sum(len(str(x)) for x in v.get('enum',[]))
        if len(v.get('enum',[]))>250 and sum(len(x) for x in v['enum'] if isinstance(x,str))>15000:raise SandboxError('schema_error','Oversized string enum.')
        if 'anyOf' in v:
            result['anyof_variants']+=len(v['anyOf'])
            for child in v['anyOf']:visit(child,depth)
        elif v['type']=='object':
            assert v['additionalProperties'] is False and set(v['required'])==set(v['properties']);result['closed_objects']+=1;result['properties']+=len(v['properties']);result['name_enum_characters']+=sum(map(len,v['properties']))
            for child in v['properties'].values():visit(child,depth+1)
        elif v['type']=='array':visit(v['items'],depth+1)
    visit(s,1)
    if result['properties']>5000 or result['enum_values']>1000 or result['name_enum_characters']>120000 or result['maximum_depth']>10:raise SandboxError('schema_error','Published schema size limit exceeded.')
    return result
