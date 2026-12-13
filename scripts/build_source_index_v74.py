"""Re-open user-supplied original books; produce traceable lexical anchors, not claim verification."""
import argparse,hashlib,json,re,zipfile
from pathlib import Path
from collections import defaultdict

def words(s): return re.findall(r'[a-z0-9]+',s.lower())
def normalize(s): return ' '.join(words(s))
def epub_parts(path):
 from bs4 import BeautifulSoup
 with zipfile.ZipFile(path) as z:
  for name in z.namelist():
   if name.lower().endswith(('.xhtml','.html','.htm')):
    try:
     soup=BeautifulSoup(z.read(name),'html.parser')
     for t in soup(['script','style']):t.decompose()
     yield name,soup.get_text(' ',strip=True)
    except Exception:continue

def pdf_parts(path):
 import fitz
 doc=fitz.open(path)
 try:
  for i in range(len(doc)):
   yield f'pdf-page-{i+1}',doc[i].get_text('text')
 finally:doc.close()

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--books-dir',required=True);ap.add_argument('--output');a=ap.parse_args()
 root=Path(__file__).resolve().parents[1];books=Path(a.books_dir)
 cards=json.loads((root/'knowledge/mechanisms/mechanism-cards.json').read_text())
 old=json.loads((root/'knowledge/qualification/passage-evidence-v73.json').read_text());meta={x['mechanism_id']:x for x in old}
 grouped=defaultdict(list)
 for c in cards:grouped[c['source_code']].append(c)
 results=[]
 for code,group in grouped.items():
  filename=meta[group[0]['id']]['source_filename'];path=books/filename
  if not path.is_file():
   results.extend({'mechanism_id':c['id'],'book_code':code,'status':'source-file-missing','source_filename':filename} for c in group);continue
  content_hash=hashlib.sha256(path.read_bytes()).hexdigest()
  # Index each source once; source matches use mechanism-specific title and trigger.
  probes={c['id']:[normalize(c['mechanism']),normalize(c['trigger'])] for c in group}
  matches={c['id']:[] for c in group}
  parts=epub_parts(path) if path.suffix.lower()=='.epub' else pdf_parts(path)
  for locator,raw in parts:
   normalized=normalize(raw)
   if not normalized:continue
   for c in group:
    if len(matches[c['id']])>=3:continue
    for term in probes[c['id']]:
     if len(term)<7:continue
     # Require exact phrase; no fuzzy claims.
     if term in normalized:
      matches[c['id']].append({'locator':locator,'matched_phrase':term,'locator_type':'epub-member' if path.suffix.lower()=='.epub' else 'pdf-page'})
      break
  for c in group:
   results.append({'mechanism_id':c['id'],'book_code':code,'source_filename':filename,'source_sha256':content_hash,'chapter_hint_unverified':meta[c['id']].get('chapter_anchor_from_v7_2'),'matches':matches[c['id']],'status':'lexical-anchor-only' if matches[c['id']] else 'no-exact-phrase-match','claim_verified':False,'reviewer':None,'reviewed_at':None,'review_note':None})
 out=Path(a.output) if a.output else root/'knowledge/qualification/source-index-v74.json'
 out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(results,ensure_ascii=False,indent=2))
 print(json.dumps({'total':len(results),'lexical_anchors':sum(bool(x['matches']) for x in results),'claim_verified':0,'missing_books':sum(x['status']=='source-file-missing' for x in results),'output':str(out)}))
if __name__=='__main__':main()
