#!/usr/bin/env python3
import argparse,re,subprocess,sys
AI=re.compile(r'(?:claude|anthropic|chatgpt|openai|copilot|gemini|cursor|windsurf|codeium|amazon\s*q|devin|tabnine)',re.I)
URL=re.compile(r'(?:claude\.ai/code|console\.anthropic\.com|anthropic\.com/.*session|chatgpt\.com/codex|openai\.com/.*session)',re.I)
TRAILER=re.compile(r'^\s*Co-Authored-By:\s*(.*?)\s*<([^>]+)>\s*$',re.I|re.M)
def git(*a): return subprocess.check_output(['git',*a],text=True,encoding='utf-8',errors='replace')
def check(sha):
 raw=git('show','-s','--format=%H%x00%an%x00%ae%x00%cn%x00%ce%x00%B',sha).split('\0',5)
 if len(raw)!=6:return [sha+': metadata parse failed']
 h,an,ae,cn,ce,msg=raw; e=[]
 for role,v in [('author',an),('author email',ae),('committer',cn),('committer email',ce)]:
  if AI.search(v):e.append(f'{h[:12]}: AI identity in {role}: {v}')
 for n,m in TRAILER.findall(msg):
  if AI.search(n) or AI.search(m):e.append(f'{h[:12]}: unauthorized AI co-author: {n} <{m}>')
 if URL.search(msg):e.append(f'{h[:12]}: AI session URL')
 return e
def main():
 p=argparse.ArgumentParser();p.add_argument('--range');p.add_argument('--message-file');a=p.parse_args();e=[]
 if a.message_file:
  m=open(a.message_file,encoding='utf-8',errors='replace').read()
  for n,v in TRAILER.findall(m):
   if AI.search(n) or AI.search(v):e.append(f'unauthorized AI co-author: {n} <{v}>')
  if URL.search(m):e.append('AI session URL in commit message')
 else:
  for h in git('rev-list',a.range or 'HEAD^..HEAD').splitlines():e.extend(check(h))
 if e:
  print('PCRC authorship policy FAILED:\\n - '+'\\n - '.join(e),file=sys.stderr);return 1
 print('PCRC authorship policy passed.');return 0
if __name__=='__main__':raise SystemExit(main())
