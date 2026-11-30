import argparse, pathlib, re, json
PATTERNS={'email':r'(?<![\w.])[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', 'ipv4':r'\b(?:\d{1,3}\.){3}\d{1,3}\b', 'api_key_hint':r'(?i)\b(?:api[_-]?key|secret|token)\s*[:=]\s*[A-Za-z0-9_-]{12,}'}
def audit(text):
    return {name:len(re.findall(pattern,text)) for name,pattern in PATTERNS.items()}
def scan(folder):
    results={}
    for path in pathlib.Path(folder).rglob('*'):
        if path.is_file() and path.suffix.lower() in {'.txt','.md','.csv','.json','.log'} and path.stat().st_size<1000000:
            try: results[str(path.relative_to(folder))]=audit(path.read_text(encoding='utf-8'))
            except (UnicodeError,OSError): pass
    return results
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',nargs='?',default='.');a=p.parse_args();print(json.dumps(scan(a.folder),indent=2))
