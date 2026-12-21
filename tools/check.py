#!/usr/bin/env python3
"""Check every lesson.

  python3 tools/check.py               # all lessons
  python3 tools/check.py ai-enemy ...  # only these slugs

For each lesson it compiles all <Script> blocks together as C# 9 (the version Unity uses)
against tools/stubs/Unity.cs, a hand-written model of the Unity API, with warnings as errors.
<Script check="skip"> is left out. It also checks that every <Fig name> exists, every <Quiz>
answer index is in range, and every video id (frontmatter video and more, and <Video id>)
is listed in src/data/videos.js. Needs the .NET SDK (dotnet) on the PATH.
"""
import json, re, shutil, subprocess, sys, tempfile, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
LES, FIGS = ROOT / 'src/pages/lessons', ROOT / 'src/figs'
STUBS = ROOT / 'tools/stubs/Unity.cs'
SCRIPT = re.compile(r'<Script\b([^>]*)>(.*?)</Script>', re.S)
FENCE = re.compile(r'```csharp[^\n]*\n(.*?)\n```', re.S)
VIDEOS = set(re.findall(r"^\s*'?([\w-]{11})'?\s*:", (ROOT / 'src/data/videos.js').read_text(), re.M))
CSPROJ = '''<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net8.0</TargetFramework><OutputType>Library</OutputType><LangVersion>9.0</LangVersion>
    <Nullable>disable</Nullable><ImplicitUsings>disable</ImplicitUsings><TreatWarningsAsErrors>true</TreatWarningsAsErrors>
    <NoWarn>CS0649;CS0414;CS0169;CS8632</NoWarn><DefineConstants>$(DefineConstants);UNITY_EDITOR</DefineConstants><EnableDefaultCompileItems>true</EnableDefaultCompileItems>
  </PropertyGroup>
</Project>'''
WORK = pathlib.Path(tempfile.gettempdir()) / 'pm-check'

def fm_list(fm, key):
    """Items of a simple YAML list in the frontmatter, such as more: or buildsOn:."""
    m = re.search(rf'^{key}:\s*\n((?:[ \t]+-.*\n?)+)', fm, re.M)
    return re.findall(r'-\s*"?([\w-]+)"?', m.group(1)) if m else []

def scripts_of(src):
    """The (file name, code) of every checked <Script> in a lesson, in order."""
    out = []
    for m in SCRIPT.finditer(src):
        props = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
        if props.get('check') == 'skip': continue
        f = FENCE.findall(m.group(2))
        out.append((props.get('file', f'S{len(out)}.cs'), f))
    return out

def check(path):
    src, errs = path.read_text(), []
    fm = src.split('---', 2)[1] if src.startswith('---') else ''
    vids = re.findall(r'^video:\s*"?([\w-]+)', fm, re.M) + fm_list(fm, 'more') + re.findall(r'<Video id="([\w-]+)"', src)
    if not re.search(r'^video:', fm, re.M): errs.append('no main video in frontmatter')
    errs += [f'video {v} is not in videos.js' for v in vids if v not in VIDEOS]
    for name in re.findall(r'<Fig name="([^"]+)"', src):
        if not (FIGS / f'{name}.svg').exists(): errs.append(f'missing figure {name}')
    for qm in re.finditer(r'<Quiz q=\{(\[.*?\])\}\s*/>', src, re.S):
        for i, (o, a) in enumerate(re.findall(r'o:\s*\[(.*?)\]\s*,\s*a:\s*(\d+)', qm.group(1), re.S)):
            n = len(re.findall(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"", o))
            if int(a) >= n: errs.append(f'quiz question {i + 1}: answer {a} but {n} options')
    files = []
    for name, f in scripts_of(src):
        if len(f) != 1: errs.append(f'Script {name}: needs exactly one csharp fence'); continue
        files.append((name, f[0]))
    # buildsOn: lessons whose finished scripts this lesson uses (for example Weapon.cs from attach-guns).
    base = {}
    def gather(slug, seen):
        if slug in seen: return
        seen.add(slug)
        other = LES / f'{slug}.mdx'
        if not other.exists(): errs.append(f'buildsOn {slug}: no such lesson'); return
        osrc = other.read_text()
        ofm = osrc.split('---', 2)[1] if osrc.startswith('---') else ''
        for dep in fm_list(ofm, 'buildsOn'): gather(dep, seen)   # earlier lessons first
        for name, f in scripts_of(osrc):
            if len(f) == 1: base[name] = f[0]                     # later lessons win
    seen = set()
    for slug in fm_list(fm, 'buildsOn'): gather(slug, seen)
    n = len(files)
    # A file shown more than once (a first version, then a finished one): the last copy is
    # built with all the other scripts, then each earlier copy is built in its place.
    final = {}
    for name, code in files: final[name] = code
    for name in final: base.pop(name, None)
    builds = [dict(final)]
    for i, (name, code) in enumerate(files):
        if code != final[name]:
            b = dict(final); b[name] = code; builds.append(b)
    for k, b in enumerate(builds if files else []):
        if WORK.exists(): shutil.rmtree(WORK)
        WORK.mkdir(parents=True)
        (WORK / 'check.csproj').write_text(CSPROJ)
        shutil.copy(STUBS, WORK / 'UnityStubs.cs')
        for name, code in {**base, **b}.items(): (WORK / name).write_text(code + '\n')
        r = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary', str(WORK / 'check.csproj')], capture_output=True, text=True)
        if r.returncode:
            tag = '' if k == 0 else ' (earlier version)'
            seen = set()
            for line in (r.stdout + r.stderr).splitlines():
                mm = re.search(r'([\w.]+\.cs)\((\d+),(\d+)\): (?:error|warning) (\w+): (.*?) \[', line)
                if mm and mm.group(0) not in seen:
                    seen.add(mm.group(0)); errs.append(f'{mm.group(1)}:{mm.group(2)} {mm.group(4)} {mm.group(5)}{tag}')
            if not seen: errs.append('build failed:\n' + (r.stdout + r.stderr)[-1500:])
    return n, errs

def main():
    slugs = [a for a in sys.argv[1:] if not a.startswith('-')]
    paths = [LES / f'{s}.mdx' for s in slugs] if slugs else sorted(LES.glob('*.mdx'))
    bad = 0
    for p in paths:
        n, errs = check(p)
        print(f'{p.stem}: {n} scripts compiled, {len(errs)} problems')
        for e in errs: print('   ', e)
        bad += len(errs)
    sys.exit(1 if bad else 0)
main()
