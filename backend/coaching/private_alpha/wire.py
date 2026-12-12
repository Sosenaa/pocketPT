"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""
from copy import deepcopy
import hashlib,json

class SandboxError(ValueError):
    def __init__(self,code,message):self.code=code;super().__init__(message)

def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)

def fingerprint(value):return hashlib.sha256(canonical(value).encode()).hexdigest()

def obj(fields):return {'type':'object','properties':fields,'required':list(fields),'additionalProperties':False}

def array(items,limit=16):return {'type':'array','items':items,'maxItems':limit}

def enum(values):return {'type':'string','enum':list(values)}

def text(limit=500):return {'type':'string','maxLength':limit}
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
def unpack(raw):
    if not isinstance(raw,str):return deepcopy(raw)
    def pairs(rows):
        d={}
        for k,v in rows:
            if k in d:raise ValueError('Duplicate JSON key.')
            d[k]=v
        return d
    def invalid(_):raise ValueError('Nonfinite JSON.')
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=invalid)
def parse(value,s):
    v=unpack(value)
    def trim(x):
        if isinstance(x,dict):return {k:trim(z) for k,z in x.items() if k!='minLength'}
        if isinstance(x,list):return [trim(z) for z in x]
        return x
    check(v,trim(s))
    def lengths(x,t,path='$'):
        if t.get('type')=='string' and len(x.strip())<t.get('minLength',0):raise SandboxError('invalid_tool_arguments','Meaningful text below minimum at '+path)
        if t.get('type')=='object':
            for k,z in t['properties'].items():lengths(x[k],z,path+'/'+k)
        if t.get('type')=='array':
            for i,z in enumerate(x):lengths(z,t['items'],path+'/'+str(i))
    lengths(v,s);return v
