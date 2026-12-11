"""Small closed-schema subset shared by mock wire validation and critique."""
from copy import deepcopy
import hashlib
import json


class SandboxError(ValueError):
    def __init__(self,code,message):self.code=code;super().__init__(message)


def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
def fingerprint(value):return hashlib.sha256(canonical(value).encode()).hexdigest()
def obj(fields):return {'type':'object','properties':fields,'required':list(fields),'additionalProperties':False}
def array(items,limit=16):return {'type':'array','items':items,'maxItems':limit}
def enum(values):return {'type':'string','enum':list(values)}
def text(limit=500):return {'type':'string','maxLength':limit}


def check(value,schema,path='$'):
    """Validate ONLY the emitted subset; unknown schema keywords fail closed."""
    allowed={'type','properties','required','additionalProperties','items','enum','minimum','maximum','maxItems','maxLength'}
    if set(schema)-allowed:raise SandboxError('schema_error','Unimplemented schema keyword at '+path)
    kind=schema['type']
    if kind=='object':
        if not isinstance(value,dict) or set(value)!=set(schema['properties']):raise SandboxError('invalid_response','Closed object mismatch at '+path)
        if schema.get('additionalProperties') is not False or set(schema['required'])!=set(schema['properties']):raise SandboxError('schema_error','Strict required closed objects required.')
        for key,child in schema['properties'].items():check(value[key],child,path+'.'+key)
    elif kind=='array':
        if not isinstance(value,list) or len(value)>schema['maxItems']:raise SandboxError('invalid_response','Invalid bounded array at '+path)
        for i,item in enumerate(value):check(item,schema['items'],path+f'[{i}]')
    elif kind=='string':
        if not isinstance(value,str) or len(value)>schema.get('maxLength',10000):raise SandboxError('invalid_response','Invalid text at '+path)
    elif kind=='integer':
        if type(value) is not int or value<schema.get('minimum',value) or value>schema.get('maximum',value):raise SandboxError('invalid_response','Invalid integer at '+path)
    else:raise SandboxError('schema_error','Unknown schema type.')
    if 'enum' in schema and value not in schema['enum']:raise SandboxError('invalid_response','Invalid enum at '+path)


def parse(raw,schema):
    def pairs(rows):
        d={}
        for key,value in rows:
            if key in d:raise SandboxError('invalid_response','Duplicate JSON field: '+key)
            d[key]=value
        return d
    try:value=json.loads(raw,object_pairs_hook=pairs) if isinstance(raw,str) else deepcopy(raw)
    except (json.JSONDecodeError,TypeError) as e:raise SandboxError('invalid_response','Malformed JSON response.') from e
    check(value,schema);return value


def records_to_map(rows,key):
    result={}
    for r in rows:
        if r[key] in result:raise SandboxError('invalid_response','Duplicate strategic identity/day.')
        result[r[key]]={k:v for k,v in r.items() if k!=key}
    return result
