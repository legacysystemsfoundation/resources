
import re, sys, json, glob
R=re.compile(r'(?P<type>int32)\s+(?P<name>\w*(?:_ts|_timestamp|_seconds))\s*=\s*\d+;', re.I)
def scan_file(p):
    out=[]
    for i,line in enumerate(open(p,encoding='utf-8',errors='ignore'), start=1):
        m=R.search(line)
        if m:
            out.append({'file':p,'line':i,'rule_id':'protobuf_epoch_int32','severity':'high','hint':'Use int64 for epoch seconds in protobuf','excerpt':line.strip()})
    return out
if __name__=='__main__':
    files=sys.argv[1:] or glob.glob('**/*.proto', recursive=True)
    findings=[f for p in files for f in scan_file(p)]
    print(json.dumps({'findings':findings,'count':len(findings)}, indent=2))
    sys.exit(1 if findings else 0)
