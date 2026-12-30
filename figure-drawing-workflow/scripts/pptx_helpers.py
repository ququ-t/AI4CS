"""Bridge to the already-proven JS native drawing approach, not a new plotting stack.

API in native_helpers.mjs:
  makeFigure(width_pt,height_pt,colors,{fontFamily,...})
  .section(id,x,y,width,title); .text; .shape; .line; .arrow; .circle
  .align(names,'left'|'right'|'top'|'bottom'|'centerX'|'centerY')
  .translate(names,dx,dy); await .save(output_dir) -> native candidate + object manifest.
All geometry uses pt. Circle input is center+radius, not upper-left. Arrow body/tip
are separate objects: translate both together or a grouped arrow. Align nodes before
routing connectors; paths do not auto-route. Generic styles contain no paper data.

CLI build runs a paper-specific .mjs via Node with a safe argument list.
CLI group reuses the validated PowerPoint grouping behavior on a TEMP COPY only.
No experiment CSV/JSON is required. The paper builder reads the draft / embeds only
verified results with source comments. No software is installed by this module.
"""
import argparse,json,os,shutil,subprocess,sys,tempfile,zipfile
from pathlib import Path
try:
 from lxml import etree as ET
except ImportError:
 ET=None
ROOT=Path(__file__).resolve().parent

def runtime_path():
 override=os.environ.get('FIGURE_RUNTIME_DEPENDENCIES')
 if override:return Path(override).expanduser().resolve()
 # Bundled runtimes place executables in dependencies/{python,node}[/bin].
 candidates=[]
 for executable in (sys.executable,shutil.which('node')):
  if not executable:continue
  folder=Path(executable).resolve().parent
  if folder.name.lower()=='bin':folder=folder.parent
  if folder.name.lower() in ('python','node'):
   root=folder.parent
   if (root/'node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs').is_file():return root
   candidates.append(root)
 return candidates[0] if candidates else Path(sys.prefix)
def shell_path():
 bundled=runtime_path()/'native/powershell/pwsh.exe'
 return str(bundled) if bundled.is_file() else (shutil.which('pwsh') or shutil.which('powershell'))

def call(args,cwd=None):
 r=subprocess.run([str(a) for a in args],cwd=cwd,env={**os.environ,'FIGURE_RUNTIME_DEPENDENCIES':str(runtime_path())},text=True,encoding='utf-8',errors='replace',capture_output=True)
 if r.stdout:print(r.stdout,end='')
 if r.returncode:raise RuntimeError((r.stderr or r.stdout or 'Command failed').strip())
 return r

def group(source,output,manifest):
 if ET is None:raise RuntimeError('Native package grouping needs installed lxml; no automatic install')
 source,output,manifest=map(lambda p:Path(p).resolve(),(source,output,manifest))
 if source==output or output.exists():raise ValueError('Grouping requires a NEW output path; original never overwritten')
 if not source.is_file() or not manifest.is_file():raise ValueError('Input PPTX and object manifest must exist')
 names=json.loads(manifest.read_text(encoding='utf-8'));assert isinstance(names,list),'Manifest must be the objects.json array emitted by helper'
 shell=shell_path()
 if not shell:raise RuntimeError('PowerShell is unavailable; native grouping was not executed')
 output.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='figure-group-') as td:
  unlocked=Path(td)/'unlocked.pptx'
  with zipfile.ZipFile(source) as src,zipfile.ZipFile(unlocked,'w',zipfile.ZIP_DEFLATED) as dst:
   for item in src.infolist():
    data=src.read(item.filename)
    if item.filename.startswith('ppt/slides/slide') and item.filename.endswith('.xml'):
     root=ET.fromstring(data)
     for el in root.iter():el.attrib.pop('noGrp',None)
     data=ET.tostring(root,encoding='utf-8',xml_declaration=True,standalone=True)
    dst.writestr(item,data)
  call([shell,'-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass','-File',ROOT/'group_native.ps1','-InputPptx',unlocked,'-OutputPptx',output,'-Manifest',manifest])
 if not output.is_file():raise RuntimeError('PowerPoint grouping did not produce output')

def main():
 p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);sub=p.add_subparsers(dest='cmd',required=True)
 sub.add_parser('doctor');b=sub.add_parser('build');b.add_argument('--script',required=True);b.add_argument('--cwd');b.add_argument('args',nargs=argparse.REMAINDER)
 g=sub.add_parser('group');g.add_argument('--input',required=True);g.add_argument('--output',required=True);g.add_argument('--manifest',required=True)
 a=p.parse_args()
 try:
  if a.cmd=='doctor':
   rt=runtime_path();print(json.dumps({'python':sys.executable,'node':shutil.which('node'),'artifact_tool_exists':(rt/'node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs').is_file(),'runtime':str(rt),'powershell':shell_path(),'powerpoint':'not_run: tested only by actual group/render command'},indent=2));return 0
  if a.cmd=='build':
   n=shutil.which('node');s=Path(a.script).resolve()
   if not n or not s.is_file():raise ValueError('Node or specified paper build script unavailable')
   return call([n,s,*([x for x in a.args if x!='--'])],cwd=Path(a.cwd).resolve() if a.cwd else s.parent).returncode
  group(a.input,a.output,a.manifest);print('Grouped native PPTX: '+str(Path(a.output).resolve()));return 0
 except (ValueError,RuntimeError,OSError,AssertionError,zipfile.BadZipFile) as e:print('pptx_helpers: '+str(e),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
