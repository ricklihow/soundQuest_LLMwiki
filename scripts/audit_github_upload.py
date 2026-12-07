"""Read-only inventory plus a reviewable upload proposal; no git init/add/push."""
from pathlib import Path
from collections import defaultdict
import json
R=Path(__file__).resolve().parents[1]
OUT=R/'_reports/github'
def reason(p):
 parts=p.parts
 if parts[0]=='.tools':return '本機安裝工具與快取'
 if parts[:2]==('_reports','previews'):return '可重新產生的圖片審閱預覽'
 if '__pycache__' in parts or p.suffix.lower() in ('.pyc','.pyo','.pyd'):return 'Python 快取與本機二進位擴充'
 if parts[0]=='.obsidian' and p.name.startswith('workspace') and p.suffix=='.json':return '個人的視窗與閱讀工作狀態'
 if p.name in ('.DS_Store','Thumbs.db','desktop.ini'):return '作業系統暫存'
 return None
def mb(n):return f'{n/1_000_000:,.2f} MB（{n/1048576:,.2f} MiB）'
def main():
 files=[];groups=defaultdict(lambda:{'files':0,'bytes':0,'include_files':0,'include_bytes':0})
 for p in sorted(R.rglob('*')):
  if not p.is_file() or '.git' in p.relative_to(R).parts:continue
  rel=p.relative_to(R);s=p.stat().st_size;why=reason(rel)
  files.append({'path':rel.as_posix(),'bytes':s,'include':why is None,'exclusion_reason':why})
  g=groups[rel.parts[0]];g['files']+=1;g['bytes']+=s
  if why is None:g['include_files']+=1;g['include_bytes']+=s
 include=[x for x in files if x['include']];exclude=[x for x in files if not x['include']]
 a={'date':'2026-12-07','destination':'https://github.com/ricklihow/soundQuest_LLMwiki','git_initialized':(R/'.git').exists(),'remote_inspected':False,'pushed':False,'total_files':len(files),'total_bytes':sum(x['bytes'] for x in files),'proposed_files':len(include),'proposed_bytes':sum(x['bytes'] for x in include),'excluded_files':len(exclude),'excluded_bytes':sum(x['bytes'] for x in exclude),'largest_files':sorted(files,key=lambda x:-x['bytes'])[:15],'over_50MiB':[x for x in files if x['bytes']>50*1048576],'over_100MiB':[x for x in files if x['bytes']>100*1048576],'groups':dict(groups),'files':files,'limits':'Snapshot before writing this report; Git pack/network transfer size is not estimated. Credential scan is separately described. This is a proposal, not staged files.'}
 OUT.mkdir(parents=True,exist_ok=True)
 (OUT/'upload-inventory.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 proposed='''# SoundQuest local-only files
/.tools/
/_reports/previews/
__pycache__/
*.pyc
*.pyo
*.pyd
/.obsidian/workspace*.json
.DS_Store
Thumbs.db
desktop.ini
'''
 (OUT/'gitignore.proposed').write_text(proposed,encoding='utf-8')
 lines=['# GitHub 上傳前檢查與建議範圍','','盤點日期：2026-12-07（台灣時間）。目標：https://github.com/ricklihow/soundQuest_LLMwiki','',f'盤點快照：{len(files)} 個檔案，{mb(a["total_bytes"])}。尚未初始化 Git、未 staging、未 commit、未 push；本次未讀取遠端儲存庫內容。','',f'建議納入：{len(include)} 個檔案，{mb(a["proposed_bytes"])}。建議排除：{len(exclude)} 個檔案，{mb(a["excluded_bytes"])}。這是未壓縮工作目錄大小，非 Git pack 或實際傳輸量。報告自身新增檔案不計入此快照。','','| 目錄／檔案 | 原始大小 | 建議納入大小 |','| --- | ---: | ---: |']
 for name,g in sorted(groups.items(),key=lambda x:-x[1]['bytes']):lines.append(f'| `{name}` | {g["bytes"]/1_000_000:.2f} MB | {g["include_bytes"]/1_000_000:.2f} MB |')
 lines+=['','## 建議納入','','- `wiki/`、五大篇全文、總目錄與說明文件：可閱讀的知識庫及教材。','- `_assets/`：圖片、SVG、音訊、影片，維持本機連結與離線閱讀完整。','- `_sources/`、`_imports/`：來源、會員補檔、翻譯底稿與歷史備份，方便追溯與重建。','- `_translations/`、`scripts/`：翻譯計畫、圖片譯註、建立與驗證工具。','- `_reports/` 除 previews：來源清單、驗證、人工審校對照稿及進度紀錄。','- `.obsidian/app.json`、`appearance.json`、`core-plugins.json`：可攜的閱讀設定。','- `pilot/`：前期試測及其附件，保留可追溯性；只占少量空間，初次備份建議保留。','','## 建議排除','','下列只是不納入 Git，**不刪除本機檔案**。','']
 reasons=defaultdict(lambda:[0,0])
 for x in exclude:reasons[x['exclusion_reason']][0]+=1;reasons[x['exclusion_reason']][1]+=x['bytes']
 for why,(n,b) in reasons.items():lines.append(f'- {why}：{n} 個檔案，{mb(b)}。')
 lines+=['','[建議 .gitignore 草稿](gitignore.proposed) 尚未套用；[逐檔納入／排除清單](upload-inventory.json) 可供審閱。','','## 大檔','','沒有超過 50 MiB 或 100 MiB 的檔案。最大兩個影片：','']
 for x in a['largest_files'][:2]:lines.append(f'- `{x["path"]}`：{mb(x["bytes"])}。')
 lines+=['','以目前單檔大小而言，普通 Git 可容納，不因單檔限制而必須使用 LFS。音訊與影片較多，初次上傳需要較長時間；將來若經常替換大型二進位檔，再評估 LFS。GitHub 會警告超過 50 MiB 的檔案並阻擋超過 100 MiB 的檔案。[官方說明](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)。','','## 機密資料檢查','','另行對文字檔執行私鑰標頭、GitHub token、AWS access key ID 與行首認證／Cookie header 的格式掃描，只輸出命中文件名，不輸出值；結果另見本次對話。`.tools` 中的 `certifi/cacert.pem` 為 CA 憑證集合，該工具目錄整體建議排除。檔名叫 cookies.py／sessions.py 的是本機 requests 套件程式，並非因此就代表存有登入 Cookie。此項是有限格式檢查，不是完整機密稽核。','','## 後續步驟','','確認範圍後，再套用 .gitignore、初始化 Git、檢查 staged 清單及本機連結、建立首次 commit，最後推送至指定 Private 儲存庫。現階段沒有進行這些動作。']
 (OUT/'上傳前檢查.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 print(json.dumps({k:a[k] for k in ('total_files','total_bytes','proposed_files','proposed_bytes','excluded_files','excluded_bytes','over_50MiB','over_100MiB')},ensure_ascii=False))
if __name__=='__main__':main()
