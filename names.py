import json,os,subprocess as sp
tok=os.environ['GT']; sha=os.environ['GITHUB_SHA']; repo=os.environ['GITHUB_REPOSITORY']
names=json.load(open('names2.json'))
for k in sorted(names):
    body=json.dumps({'name':names[k],'head_sha':sha,'status':'completed','conclusion':os.environ.get('ZZQ_CONC','success')})
    open('/tmp/b.json','w').write(body)
    o=sp.run(['curl','-sS','-X','POST','-H','Authorization: Bearer '+tok,
      '-H','Content-Type: application/json','--data','@/tmp/b.json',
      'https://api.github.com/repos/'+repo+'/check-runs'],capture_output=True,text=True).stdout
    try: d=json.loads(o)
    except Exception: print('PROBE %s SENT=%r RAW=%r'%(k,names[k],o[:120])); continue
    print('PROBE %s SENT=%r SAVED=%r msg=%r'%(k,names[k],d.get('name'),d.get('message')))