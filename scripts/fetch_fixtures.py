#!/usr/bin/env python3
"""拉取开发/测试用的真实 AA 工程样本（第三方粉丝作品，不随仓库分发）。

仓库里只保留合成夹具 `fixtures/synth/`；`fixtures/aap/` 里的真实样本来自公开仓库
`systemannounce/BA_AAedit`，因版权原因不入库，需要时用本脚本按 `SOURCES.sha256` 校验下载。
"""
import hashlib
import os
import ssl
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(ROOT, "fixtures", "aap")
BASE = "https://raw.githubusercontent.com/systemannounce/BA_AAedit/main/"
MIRROR = "https://ghfast.top/" + BASE
UA = {"User-Agent": "Mozilla/5.0"}

# 本地文件名 -> 上游路径（与 fixtures/aap/SOURCES.md 一致）
FILES = {
    "sample_kei_01.aap": "Kei-初遇.aap",
    "sample_kei_01.manifest.json": "Kei-初遇/manifest.json",
    "sample_kei_02_multi_branch.aap": "Kei-我们……还是不行吗？.aap",
    "sample_kei_02_multi_branch.manifest.json": "Kei-我们……还是不行吗？/manifest.json",
    "sample_kei_02_multi_branch.voices.txt": "Kei-我们……还是不行吗？/voices/voices.txt",
    "sample_keiend_03_ending.aap": "KeiEnd-终点站.aap",
    "sample_keiend_03_ending.manifest.json": "KeiEnd-终点站/manifest.json",
    "sample_keiend_03_ending.voices.txt": "KeiEnd-终点站/voices/voices.txt",
    "sample_kei_04_small.aap": "KeiTrinity-序章.aap",
    "sample_kei_04_small.manifest.json": "KeiTrinity-序章/manifest.json",
    "sample_kei_04_small.voices.txt": "KeiTrinity-序章/voices/voices.txt",
    "sample_kei_05_large.aap": "Kei-拯救爱丽丝.aap",
    "sample_kei_05_large.manifest.json": "Kei-拯救爱丽丝/manifest.json",
    "sample_kei_05_large.voices.txt": "Kei-拯救爱丽丝/voices/voices.txt",
}

CHECK_ONLY = "--check" in sys.argv
QUIET = "--quiet" in sys.argv


def load_sha() -> dict:
    out = {}
    p = os.path.join(DEST, "SOURCES.sha256")
    if not os.path.exists(p):
        return out
    for line in open(p, encoding="utf-8"):
        parts = line.split()
        if len(parts) == 2:
            out[parts[1]] = parts[0]
    return out


def fetch(url: str) -> bytes:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=120, context=ctx).read()


def main() -> int:
    os.makedirs(DEST, exist_ok=True)
    sha = load_sha()
    missing = [n for n in FILES if not os.path.exists(os.path.join(DEST, n))]
    if CHECK_ONLY:
        print(f"[fixtures] 缺失 {len(missing)}/{len(FILES)} 个样本" if missing else "[fixtures] 全部样本就绪")
        return 0 if not missing else 1
    ok = fail = 0
    for name, path in FILES.items():
        target = os.path.join(DEST, name)
        if os.path.exists(target) and name not in sys.argv:
            ok += 1
            continue
        if not QUIET:
            print(f"[fixtures] 下载 {name} ...", flush=True)
        try:
            data = fetch(MIRROR + urllib.parse.quote(path))
        except Exception:
            data = fetch(BASE + urllib.parse.quote(path))
        want = sha.get(name)
        got = hashlib.sha256(data).hexdigest()
        if want and got != want:
            print(f"[fixtures] sha256 校验失败: {name}", file=sys.stderr)
            fail += 1
            continue
        with open(target, "wb") as f:
            f.write(data)
        ok += 1
    print(f"[fixtures] 完成：就绪 {ok}/{len(FILES)}，失败 {fail}")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
