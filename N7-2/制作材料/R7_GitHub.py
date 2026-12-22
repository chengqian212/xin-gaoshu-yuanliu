"""Publish the authorized N7-2 files and verify downloads; credentials stay in memory."""
from pathlib import Path
from urllib.parse import quote
import base64, concurrent.futures, hashlib, importlib.util, json, os, subprocess, sys
import requests

ROOT = Path(__file__).resolve().parent.parent
REPO = "chengqian212/xin-gaoshu-yuanliu"
API = "https://api.github.com/repos/" + REPO
GH = Path(os.environ.get("LOCALAPPDATA", "")) / "Temp/codex-github-cli/bin/gh.exe"
EVIDENCE = ROOT / "制作材料/证据"
VERSION = json.loads((ROOT / "制作材料/构建配置.json").read_text(encoding="utf-8"))["version"]

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")

def headers():
    token = subprocess.run([str(GH), "auth", "token", "--hostname", "github.com"],
                           capture_output=True, text=True, check=True).stdout.strip()
    return {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28"}

def api(method, path, payload=None):
    r = requests.request(method, API + path, headers=AUTH, json=payload, timeout=90)
    if not r.ok:
        raise RuntimeError(f"{method} {path}: HTTP {r.status_code}")
    return r.json()

def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def commit(files, message):
    assert files and all(p.startswith("N7-2/") for p in files)
    before = api("GET", "/git/ref/heads/main")["object"]["sha"]
    old_tree = api("GET", "/git/commits/" + before)["tree"]["sha"]
    existing = {x["path"]: x["sha"] for x in api("GET", "/git/trees/" + old_tree + "?recursive=1")["tree"]
                if x["type"] == "blob"}
    def blob(item):
        name, path = item
        raw = path.read_bytes()
        oid = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if existing.get(name) != oid:
            oid = api("POST", "/git/blobs", {"content": base64.b64encode(raw).decode(),
                                           "encoding": "base64"})["sha"]
        return {"path": name, "mode": "100644", "type": "blob", "sha": oid}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        entries = list(pool.map(blob, files.items()))
    tree = api("POST", "/git/trees", {"base_tree": old_tree, "tree": entries})["sha"]
    sha = api("POST", "/git/commits", {"message": message, "parents": [before], "tree": tree})["sha"]
    api("PATCH", "/git/refs/heads/main", {"sha": sha, "force": False})
    return {"repository": REPO, "branch": "main", "commit": sha, "parent": before,
            "files": [{"path": n, "sha256": file_hash(p), "bytes": p.stat().st_size}
                      for n, p in files.items()]}

def package_module():
    spec = importlib.util.spec_from_file_location("n72_package", ROOT / "制作材料/R7_package.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def current_assets():
    m = load(ROOT / "素材清单.json")
    paths = {(ROOT / "notebook" / a.get("local_path", a["path"])).resolve() for a in m["resources"]}
    paths.add(ROOT / "交互/H7-2a_轨道数据.js")
    assert all(p.is_file() and p.is_relative_to(ROOT) for p in paths)
    return {"N7-2/" + p.relative_to(ROOT).as_posix(): p for p in sorted(paths)}

def verify_assets():
    a = load(EVIDENCE / "R7_GitHub素材提交.json")
    records = []
    for item in a["files"]:
        rel = item["path"].removeprefix("N7-2/")
        raw_url = "https://raw.githubusercontent.com/" + REPO + "/" + a["commit"] + "/" + quote(item["path"])
        raw = requests.get(raw_url, timeout=60)
        raw.raise_for_status()
        assert hashlib.sha256(raw.content).hexdigest() == item["sha256"], rel
        record = {"path": rel, "raw_url": raw_url, "sha256_identity": True}
        if rel.endswith((".html", ".js", ".mp4")):
            url = "https://chengqian212.github.io/xin-gaoshu-yuanliu/" + quote(item["path"])
            response = requests.get(url, timeout=60)
            response.raise_for_status()
            assert hashlib.sha256(response.content).hexdigest() == item["sha256"], url
            record.update(pages_url=url, pages_content_type=response.headers.get("Content-Type"),
                          pages_bytes_identity=True)
        records.append(record)
    report = {"version": VERSION, "asset_commit": a["commit"], "resources": records,
              "scope": "真实网络GET及完整字节哈希核验，不等于浏览器显示、Canvas操作或视频播放"}
    dump(EVIDENCE / "R7_GitHub素材核验.json", report)
    print(json.dumps({"verified_files": len(records), "asset_commit": a["commit"]}))

def publish_final():
    module = package_module()
    # Only the current declared bundle files, never old archives or other units.
    files = {"N7-2/" + p.relative_to(ROOT).as_posix(): p for p in module.files()}
    files["N7-2/完整资源包.zip"] = module.ZIP
    report = commit(files, "Publish N7-2 " + VERSION + ": verified Notebook reading layout")
    dump(EVIDENCE / "R7_GitHub教材提交.json", report)
    print(json.dumps({"commit": report["commit"], "file_count": len(files)}))

def sync_local():
    report = load(EVIDENCE / "R7_GitHub教材提交.json")
    work = ROOT.parents[1] / "交付包/复查" / ("N72_GitHub_" + report["commit"][:12])
    work.mkdir(parents=True, exist_ok=True)
    def download(item):
        url = "https://raw.githubusercontent.com/" + REPO + "/" + report["commit"] + "/" + quote(item["path"])
        response = requests.get(url, timeout=90)
        response.raise_for_status()
        assert hashlib.sha256(response.content).hexdigest() == item["sha256"], item["path"]
        relative = Path(item["path"]).relative_to("N7-2")
        tmp = work / relative
        tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_bytes(response.content)
        return item, relative, tmp
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        verified = list(pool.map(download, report["files"]))
    downloaded = []
    for item, relative, tmp in verified:
        destination = ROOT / relative if str(relative) != "完整资源包.zip" else package_module().ZIP
        destination.write_bytes(tmp.read_bytes())
        assert file_hash(destination) == item["sha256"]
        downloaded.append(item["path"])
    result = {"version": VERSION, "commit": report["commit"], "files": len(downloaded),
              "download_sha256_identity": True, "synced_back_to_active_local": True,
              "download_copy": str(work.relative_to(ROOT.parents[1])),
              "frontend": "R7-F01 pending"}
    dump(EVIDENCE / "R7_GitHub同步回本地.json", result)
    print(json.dumps(result, ensure_ascii=False))

if __name__ == "__main__":
    AUTH = headers()
    mode = sys.argv[1]
    if mode == "assets":
        files = current_assets()
        print(json.dumps({"scope": list(files), "total_bytes": sum(p.stat().st_size for p in files.values())},
                         ensure_ascii=False), flush=True)
        result = commit(files, "Upload N7-2 R7 teaching images, race page and video")
        dump(EVIDENCE / "R7_GitHub素材提交.json", result)
        print(json.dumps({"asset_commit": result["commit"], "file_count": len(files)}))
    elif mode == "verify-assets":
        verify_assets()
    elif mode == "final":
        publish_final()
    elif mode == "sync":
        sync_local()
    else:
        raise ValueError(mode)
