
import json, sys, re, yaml, glob, os
PATTERN=re.compile(r'(epoch|timestamp|ts|seconds?)$', re.I)
def scan(obj, path=''):
    issues=[]
    if isinstance(obj, dict):
        t=obj.get('type'); fmt=obj.get('format'); name=obj.get('title') or path.split('/')[-1]
        if t=='integer' and fmt=='int32' and PATTERN.search(name or ''):
            issues.append({'path':path,'hint':'Use int64 for epoch seconds','severity':'high'})
        for k,v in obj.items(): issues+=scan(v, f"{path}/{k}")
    elif isinstance(obj, list):
        for i,v in enumerate(obj): issues+=scan(v, f"{path}[{i}]")
    return issues
def main(files):
    findings=[]
    for p in files:
        data=(yaml.safe_load(open(p)) if p.endswith(('.yaml','.yml')) else json.load(open(p)))
        f=scan(data, path=os.path.basename(p))
        for i in f: i['file']=p
        findings+=f
    print(json.dumps({'findings':findings,'count':len(findings)}, indent=2))
    return 1 if findings else 0
if __name__=='__main__':
    files=sys.argv[1:] or glob.glob('**/openapi*.y*ml', recursive=True)+glob.glob('**/*.openapi.*', recursive=True)+glob.glob('**/openapi*.json', recursive=True)
    sys.exit(main(files))
