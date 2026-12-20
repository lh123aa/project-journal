#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
selftest.py -- project-journal 回归自测

在临时目录里完整跑一遍核心流程，任何一项失败都会让退出码非 0。
它是自我迭代的门禁：evolve-apply 会先跑本测试，不通过就不允许升版本。

用法： python scripts/selftest.py [--keep]
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
CLI = os.path.join(HERE, "journal.py")
PY = sys.executable

RESULTS = []


def run(args, cwd=None, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run([PY, CLI] + args, cwd=cwd, env=e,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def run_script(args, cwd=None, env=None):
    """运行 skill 目录下的任意脚本（用于 install-global 等）"""
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run([PY] + args, cwd=cwd, env=e,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def run_split(args, cwd=None, env=None):
    """运行脚本并分离 stdout/stderr（用于 --json 输出）"""
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run([PY] + args, cwd=cwd, env=e,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return (p.returncode, p.stdout.decode("utf-8", "replace"),
            p.stderr.decode("utf-8", "replace"))


def check(name, cond, detail=""):
    ok = bool(cond)
    RESULTS.append((name, ok))
    print(("[PASS] " if ok else "[FAIL] ") + name + ("" if ok else "   <- " + str(detail)[:500]))


def w(path, text):
    d = os.path.dirname(path)
    if d and not os.path.isdir(d):
        os.makedirs(d, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def r(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    keep = "--keep" in sys.argv
    tmp = tempfile.mkdtemp(prefix="pj-selftest-")
    try:
        proj = os.path.join(tmp, "proj")
        os.makedirs(os.path.join(proj, ".git"), exist_ok=True)
        root = os.path.join(proj, "project-journal")
        ledger = os.path.join(tmp, "ledger")
        env = {"PJ_LEDGER_DIR": ledger}
        bodies = os.path.join(tmp, "bodies")
        w(os.path.join(bodies, "d.md"), "- 背景：测试\n- 决定：用 A\n- 理由：便宜\n")
        w(os.path.join(bodies, "p.md"), "- 症状：测试失败\n- 根因：待查\n")
        w(os.path.join(bodies, "s.md"), "- 适用场景：同类问题\n- 步骤：\n  1. 先抓包\n")
        w(os.path.join(bodies, "secret.md"), "- 背景：临时密钥 sk-abcdefghijklmnopqrstuvwx\n- 联系：buyer@example.com\n")

        rc, out = run(["--version"])
        check("--version 输出版本号", rc == 0 and re.search(r"v[0-9]+\.[0-9]+\.[0-9]+", out), out)

        rc, out = run(["init", "--root", root, "--project", "Demo", "--stage", "S0",
                       "--hypothesis", "假设", "--success", "成功线", "--stop-loss", "止损线"])
        need = ["PROTOCOL.md", "CHARTER.md", "STATE.md", "INDEX.md", "NEXT-ACTIONS.md", "tracker.json",
                "metrics/metrics.csv", "metrics/ledger.csv", "metrics/experiments.csv", "sanitize.txt"]
        missing = [f for f in need if not os.path.isfile(os.path.join(root, f))]
        check("init 生成全部骨架文件", rc == 0 and not missing, missing or out[-400:])

        agents = os.path.join(proj, "AGENTS.md")
        check("init 注入会话锚点", "<!-- project-journal:begin -->" in r(agents), r(agents)[:200])
        t0 = json.loads(r(os.path.join(root, "tracker.json")))
        check("tracker 记录 skill_version", bool(t0.get("skill_version")), t0)

        run(["init", "--root", root, "--project", "Demo"])
        t1 = json.loads(r(os.path.join(root, "tracker.json")))
        check("重复 init 幂等（锚点不重复、created 不变）",
              r(agents).count("<!-- project-journal:begin -->") == 1 and t1.get("created") == t0.get("created"),
              r(agents).count("<!-- project-journal:begin -->"))

        # 约定：记录目录 = 项目根的子文件夹；锚点必须落在项目根，不能被上层仓库劫持
        hij = os.path.join(tmp, "hijack")
        os.makedirs(os.path.join(hij, ".git"), exist_ok=True)
        deep = os.path.join(hij, "sub", "proj")
        os.makedirs(deep, exist_ok=True)
        rc, out = run(["init", "--root", os.path.join(deep, "project-journal"), "--project", "Deep"])
        check("锚点落在项目根，不被上层仓库劫持（EV-0007）",
              os.path.isfile(os.path.join(deep, "AGENTS.md")) and not os.path.isfile(os.path.join(hij, "AGENTS.md")),
              out[-300:])

        cwdproj = os.path.join(tmp, "cwdproj")
        os.makedirs(cwdproj, exist_ok=True)
        rc, out = run(["init", "--project", "CwdDemo"], cwd=cwdproj)
        check("默认在项目根建 project-journal 子文件夹（EV-0007）",
              rc == 0 and os.path.isfile(os.path.join(cwdproj, "project-journal", "tracker.json")), out[-300:])

        # EV-0017：锚点里的 journal.py 路径必须可用。
        # 项目内自带 scripts/journal.py → 写相对路径（随仓库走）；否则 → 写当前机器脚本的绝对路径。
        def anchor_py(agents):
            am = re.search(r"开工先读.*?python \"([^\"]+)\"", agents)
            return am.group(1) if am else None

        agents = r(os.path.join(cwdproj, "AGENTS.md"))
        p1 = anchor_py(agents)
        check("锚点 journal.py 路径可用：无项目内脚本时写本机绝对路径（EV-0017）",
              p1 and os.path.isfile(p1), agents[:400])
        repo_script = os.path.join(cwdproj, "project-journal", "scripts")
        os.makedirs(repo_script, exist_ok=True)
        shutil.copy(os.path.join(HERE, "journal.py"), os.path.join(repo_script, "journal.py"))
        run(["anchor", "--root", os.path.join(cwdproj, "project-journal"), "--project-root", cwdproj])
        p2 = anchor_py(r(os.path.join(cwdproj, "AGENTS.md")))
        check("锚点 journal.py 路径可用：项目内自带脚本时写相对路径（EV-0017）",
              p2 and os.path.isfile(os.path.join(cwdproj, p2)), r(os.path.join(cwdproj, "AGENTS.md"))[:400])

        rc, out = run(["add", "--root", root, "--type", "decision", "--title", "测试决策",
                       "--body-file", os.path.join(bodies, "d.md")])
        rec = os.path.join(root, "records", "decisions", "ADR-0001-record.md")
        check("add decision 生成档案与 ID", rc == 0 and os.path.isfile(rec) and "ADR-0001" in r(os.path.join(root, "journal"))[:0] + r(os.path.join(root, "journal")) or "ADR-0001" in "".join(r(os.path.join(root, "journal", f)) for f in os.listdir(os.path.join(root, "journal"))), out[-300:])

        run(["add", "--root", root, "--type", "problem", "--title", "测试问题",
             "--body-file", os.path.join(bodies, "p.md")])
        run(["add", "--root", root, "--type", "solution", "--title", "测试解法",
             "--body-file", os.path.join(bodies, "s.md"), "--link", "PB-0001"])
        rc, out = run(["update", "--root", root, "--id", "PB-0001", "--status", "solved",
                       "--append-file", os.path.join(bodies, "s.md")])
        pb = r(os.path.join(root, "records", "problems", "PB-0001-record.md"))
        check("update 修改档案状态并追加", rc == 0 and "status: solved" in pb and "## 更新" in pb, out[-300:])

        run(["add", "--root", root, "--type", "problem", "--title", "测试问题2",
             "--body-file", os.path.join(bodies, "p.md")])
        rc, out = run(["update", "--root", root, "--id", "PB-0002", "--body-file",
                       os.path.join(bodies, "s.md")])
        pb2 = r(os.path.join(root, "records", "problems", "PB-0002-record.md"))
        check("update 支持 --body-file（EV-0016，与 add 命名对齐）",
              rc == 0 and "## 更新" in pb2 and "先抓包" in pb2, out[-300:])

        run(["metric", "--root", root, "--name", "MRR", "--value", "120", "--unit", "USD", "--source", "Stripe"])
        run(["ledger", "--root", root, "--kind", "income", "--amount", "99", "--channel", "Gumroad"])
        st = r(os.path.join(root, "STATE.md"))
        check("指标/收支进入 STATE 与 CSV",
              "MRR" in st and "净额 99.00" in st and "income" in r(os.path.join(root, "metrics", "ledger.csv")), st[:300])

        run(["stage", "--root", root, "--set", "S5", "--why", "拿到首单"])
        t2 = json.loads(r(os.path.join(root, "tracker.json")))
        check("stage 记录阶段轨迹", t2.get("stage") == "S5" and len(t2.get("stage_history", [])) == 2, t2.get("stage_history"))

        rc, out = run(["resume", "--root", root])
        check("resume 输出补液包", rc == 0 and "RESUME PACK" in out and "S5" in out, out[:300])

        rc1, out1 = run(["add", "--root", root, "--type", "milestone", "--title", "重复ID用例", "--id", "MS-0001"])
        rc2, out2 = run(["add", "--root", root, "--type", "milestone", "--title", "另一个标题", "--id", "MS-0001"])
        check("拒绝重复 ID 建档，并提示用 update（EV-0014）",
              rc1 == 0 and rc2 != 0 and "已被占用" in out2 and "update" in out2, out2[-260:])

        rc, out = run(["lint", "--root", root])
        check("干净项目 lint 通过", rc == 0, out[-400:])
        check("干净项目 lint 不产生误报 [EVOLVE]（EV-0008）",
              "[EVOLVE]" not in out, out[-400:])

        run(["add", "--root", root, "--type", "decision", "--title", "含密钥的决策",
             "--body-file", os.path.join(bodies, "secret.md")])
        rc, out = run(["lint", "--root", root])
        check("lint 检出密钥/隐私并返回 1", rc == 1 and "疑似敏感信息" in out, out[-400:])

        rc, out = run(["publish", "--root", root])
        pub = os.path.join(root, "publish")
        day = sorted(os.listdir(pub))[-1] if os.path.isdir(pub) else ""
        pubdir = os.path.join(pub, day)
        files = ["INDEX.md", "PRODUCT-SHEET.md", "CASE-STUDY.md", "LESSONS.md", "PLAYBOOK.md",
                 "METRICS.csv", "LEDGER-SUMMARY.md", "_redaction-report.md"]
        missingf = [f for f in files if not os.path.isfile(os.path.join(pubdir, f))]
        cs = r(os.path.join(pubdir, "CASE-STUDY.md"))
        check("publish 生成 8 个资产文件", rc == 0 and not missingf, missingf or out[-300:])
        check("publish 脱敏（原文不泄露）",
              "sk-abcdefghij" not in cs and "buyer@example.com" not in cs and "[已脱敏" in cs,
              cs[-300:])
        check("publish 按 links 配对问题与解法", "对应解法 SL-0001" in cs, "配对失败")
        check("publish 含关键认知车道", "关键认知与讨论" in cs, cs[:200])

        rc, out = run(["closeout", "--root", root, "--outcome", "success", "--note", "测试"])
        t3 = json.loads(r(os.path.join(root, "tracker.json")))
        check("closeout 写入终局", rc == 0 and t3.get("outcome") == "success", t3.get("outcome"))

        rc, out = run(["evolve", "--category", "logic", "--severity", "medium",
                       "--title", "自测用的假问题", "--ledger-dir", ledger], env=env)
        rc2, out2 = run(["evolve", "--category", "logic", "--severity", "medium",
                         "--title", "自测用的假问题", "--ledger-dir", ledger], env=env)
        rc3, out3 = run(["evolve-list", "--ledger-dir", ledger, "--json"], env=env)
        try:
            ents = json.loads(out3)
        except Exception:
            ents = []
        check("evolve 记录并去重",
              rc == 0 and "EV-0001" in out and "跳过" in out2 and len(ents) == 1, out + out2)

        rc, out = run(["upgrade", "--root", root])
        check("upgrade 可重复执行", rc == 0, out[-400:])

        legacy = os.path.join(tmp, "legacy", "project-journal")
        run(["init", "--root", legacy, "--project", "Old"])
        tp = os.path.join(legacy, "tracker.json")
        tj = json.loads(r(tp))
        tj.pop("protocol_hash", None)
        tj["skill_version"] = "0.0.1"
        w(tp, json.dumps(tj, ensure_ascii=False, indent=2))
        pp = os.path.join(legacy, "PROTOCOL.md")
        w(pp, re.sub(r"契约版本：v[0-9.]+", "契约版本：v0.0.1", r(pp)))
        rc, out = run(["upgrade", "--root", legacy])
        rc2, out2 = run(["lint", "--root", legacy])
        check("upgrade 刷新旧版 PROTOCOL 并消除 EVOLVE 提示（EV-0006）",
              rc == 0 and "契约版本：v" in r(pp) and "v0.0.1" not in r(pp)
              and "[EVOLVE]" not in out2 and os.path.isfile(pp + ".bak-v0.0.1"),
              out[-200:] + " || " + out2[-300:])

        fh = os.path.join(tmp, "fakehome")
        os.makedirs(os.path.join(fh, ".claude"), exist_ok=True)
        os.makedirs(os.path.join(fh, ".codex"), exist_ok=True)
        ins = os.path.join(SKILL_DIR, "scripts", "install-global.py")
        rc, out = run_script([ins, "--home", fh])
        rc2, out2 = run_script([ins, "--home", fh])
        blk = r(os.path.join(fh, ".codex", "AGENTS.md")).count("project-journal:global:begin")
        linked = os.path.isfile(os.path.join(fh, ".claude", "skills", "project-journal", "SKILL.md"))
        check("install-global 注册到各工具且幂等（EV-0009）",
              rc == 0 and rc2 == 0 and blk == 1 and linked, out[-200:] + " || " + out2[-200:])
        codex_md = r(os.path.join(fh, ".codex", "AGENTS.md"))
        skill_md = r(os.path.join(SKILL_DIR, "SKILL.md"))
        lic_txt = r(os.path.join(SKILL_DIR, "LICENSE"))
        mf = json.loads(r(os.path.join(SKILL_DIR, "manifest.json")))
        spdx_md = r(os.path.join(SKILL_DIR, "README.md"))
        check("README 不硬编码版本号（EV-0014）",
              not re.search(r"当前\s*[\x60]?v[0-9]+\.[0-9]+\.[0-9]+", spdx_md),
              [l for l in spdx_md.splitlines() if "当前" in l][:2])
        check("授权为非商用：SPDX 文本 + manifest + README 标识一致（EV-0012/0013）",
              "NonCommercial" in lic_txt and "MIT License" not in lic_txt
              and "Creative Commons Attribution-NonCommercial 4.0 International" in lic_txt
              and str(mf.get("license", "")).startswith("CC-BY-NC")
              and "CC-BY-NC-4.0" in spdx_md,
              "license=%s len=%d" % (mf.get("license"), len(lic_txt)))
        check("全局托管块无未转换占位符 @@（EV-0011）",
              "@@" not in codex_md, [l for l in codex_md.splitlines() if "@@" in l][:2])
        check("最短口令表同时进入全局块与 SKILL.md（EV-0010）",
              all(k in codex_md for k in ("跟踪项目", "记一下", "项目状态", "复盘", "结项", "出资产"))
              and "0.1 口令表" in skill_md,
              "缺失口令；codex_md 尾部=" + codex_md[-160:])

        mf_before = json.loads(r(os.path.join(SKILL_DIR, "manifest.json"))).get("version")
        rc, out = run(["evolve-apply", "--id", "EV-0001", "--bump", "patch",
                       "--summary", "dry-run 用例", "--dry-run"], env=env)
        mf_after = json.loads(r(os.path.join(SKILL_DIR, "manifest.json"))).get("version")
        check("evolve-apply --dry-run 不写文件、不改版本号（EV-0019）",
              rc == 0 and mf_before == mf_after and "dry-run" in out, out[-220:])

        farm = os.path.join(tmp, "farm")
        for nm in ("alpha", "beta"):
            d = os.path.join(farm, nm, "project-journal")
            os.makedirs(d, exist_ok=True)
            run(["init", "--root", d, "--project", nm, "--success", "s", "--stop-loss", "x"])
        rc, out = run(["health", "--root", farm])
        check("health 跨项目巡检（EV-0020）",
              rc == 0 and "alpha" in out and "beta" in out and "汇总" in out, out[-300:])
        rc, out = run(["upgrade", "--all", farm])
        check("upgrade --all 批量迁移（EV-0020）",
              rc == 0 and out.count("[OK  ]") == 2, out[-300:])

        # ---- Obsidian 生成层（不依赖 Obsidian 安装）----
        viz = os.path.join(tmp, "viz", "project-journal")
        run(["init", "--root", viz, "--project", "Viz",
             "--success", "10 单", "--stop-loss", "0 单"])
        run(["add", "--root", viz, "--type", "decision", "--title", "选择 A 方案",
             "--status", "accepted", "--body-file", os.path.join(bodies, "d.md")])
        run(["add", "--root", viz, "--type", "problem", "--title", "卡在测试",
             "--status", "open", "--body-file", os.path.join(bodies, "p.md")])
        run(["add", "--root", viz, "--type", "milestone", "--title", "首个版本上线",
             "--body-file", os.path.join(bodies, "d.md")])
        run(["metric", "--root", viz, "--name", "MRR", "--value", "120",
             "--unit", "USD", "--source", "test"])
        run(["ledger", "--root", viz, "--kind", "income", "--amount", "120",
             "--currency", "USD", "--channel", "test"])
        rc, out = run(["obsidian", "--root", viz])
        vfiles = ["HOME.md", "_views/decisions.md", "_views/problems.md",
                  "_views/milestones.md", "_views/metrics.md", "_views/reviews.md",
                  ".obsidian/app.json", ".obsidian/daily-notes.json", ".gitignore"]
        missingv = [f for f in vfiles if not os.path.isfile(os.path.join(viz, f))]
        check("obsidian 生成驾驶舱 + 五个视图", rc == 0 and not missingv,
              missingv or out[-300:])
        home = r(os.path.join(viz, "HOME.md"))
        check("HOME 链接到五个视图与档案",
              all(x in home for x in ("_views/decisions.md", "_views/problems.md",
                                      "_views/milestones.md", "_views/metrics.md",
                                      "_views/reviews.md", "ADR-0001", "PB-0001")),
              home[-400:])

        def dead_links(base):
            bad = []
            paths = [os.path.join(base, "HOME.md")] + [
                os.path.join(base, "_views", f)
                for f in os.listdir(os.path.join(base, "_views")) if f.endswith(".md")]
            for p in paths:
                txt = r(p)
                for target in re.findall(r"\]\(([^)]+)\)", txt):
                    if target.startswith(("http://", "https://", "#", "mailto:")):
                        continue
                    target = target.split("#", 1)[0].replace("%20", " ")
                    if not target:
                        continue
                    tp = os.path.normpath(os.path.join(os.path.dirname(p), target))
                    if not os.path.exists(tp):
                        bad.append(os.path.basename(p) + " -> " + target)
            return bad

        badlinks = dead_links(viz)
        check("obsidian 视图无死链", not badlinks, badlinks[:5])
        rc, out = run(["obsidian", "--root", viz, "--check"])
        check("obsidian --check 最新返回 0", rc == 0, out[-300:])
        before = {f: r(os.path.join(viz, f)) for f in ("HOME.md", "_views/decisions.md")}
        run(["obsidian", "--root", viz])
        after = {f: r(os.path.join(viz, f)) for f in before}
        check("obsidian 生成幂等（无时间戳漂移）", before == after, "内容变化")
        run(["metric", "--root", viz, "--name", "MRR", "--value", "150", "--unit", "USD"])
        rc, out = run(["obsidian", "--root", viz, "--check"])
        check("obsidian --check 能发现过期（返回 1）", rc == 1 and "STALE" in out, out[-300:])
        run(["obsidian", "--root", viz])

        # ---- 安装器计划（不下载）----
        io = os.path.join(HERE, "install-obsidian.py")
        rc, out, err = run_split(
            [io, "--dry-run", "--version", "1.14.4", "--json"],
            env={"PJ_OBSIDIAN_STATE": os.path.join(tmp, "obs-state.json")})
        try:
            plan = json.loads(out)
        except Exception:
            plan = {}
        check("install-obsidian dry-run 计划可用",
              rc == 0 and plan.get("release", {}).get("version") == "1.14.4"
              and "Obsidian-1.14.4.exe" in plan.get("release", {}).get("url", ""),
              out[-300:] + " || " + err[-200:])
        spec = importlib.util.spec_from_file_location("pj_install_obsidian", io)
        iom = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(iom)
        check("install-obsidian 接受官方 Dynalist 签名",
              iom.trusted_signer("CN=Dynalist Inc, O=Dynalist Inc, C=CA")
              and iom.trusted_signer("CN=Obsidian.md")
              and not iom.trusted_signer("CN=Evil Corp"),
              "trusted_signer")

        # ---- 一键安装（跳过 Obsidian，避免自测下载）----
        setup = os.path.join(HERE, "setup.py")
        shome = os.path.join(tmp, "setup-home")
        svault = os.path.join(tmp, "setup-vault")
        rc, out = run_script([setup, "--home", shome, "--no-obsidian", "--vault", svault])
        check("setup 一键安装（技能 + vault + 配置）",
              rc == 0 and os.path.isfile(os.path.join(svault, "HOME.md"))
              and os.path.isfile(os.path.join(shome, ".project-journal", "config.json")),
              out[-400:])
        rc, out = run_script([setup, "--home", shome, "--no-obsidian",
                              "--vault", svault, "--check"])
        check("setup --check 通过", rc == 0, out[-400:])
        rc, out, err = run_split([setup, "--home", shome, "--no-obsidian",
                                  "--vault", svault, "--check", "--json"])
        try:
            sj = json.loads(out)
        except Exception:
            sj = {}
        check("setup --check --json 纯 JSON", rc == 0 and sj.get("ok") is True,
              out[-300:] + " || " + err[-200:])
        rec = os.path.join(tmp, "record-project", "project-journal")
        run(["init", "--root", rec, "--project", "Rec", "--success", "s", "--stop-loss", "x"])
        shome2 = os.path.join(tmp, "setup-home2")
        rc, out = run_script([setup, "--home", shome2, "--no-obsidian", "--project", rec])
        try:
            rcfg = json.loads(r(os.path.join(shome2, ".project-journal", "config.json")))
        except Exception:
            rcfg = {}
        check("setup --project 支持直接传入记录目录",
              rc == 0 and rcfg.get("vault", {}).get("mode") == "record"
              and rcfg.get("vault", {}).get("record_dir") == rec,
              out[-400:] + " || " + json.dumps(rcfg, ensure_ascii=False)[:200])
        check("manifest 声明 Obsidian 可选依赖",
              ((mf.get("requires") or {}).get("optional") or {}).get(
                  "obsidian", {}).get("min_version") == "1.8.0",
              mf.get("requires"))
        jspec = importlib.util.spec_from_file_location("pj_journal_selftest", CLI)
        jm = importlib.util.module_from_spec(jspec)
        jspec.loader.exec_module(jm)
        check("LEDGER.md 使用发布版本号（EV-0024）",
              "v9.9.9" in jm.ledger_md({"version": "9.9.9", "entries": []}),
              "ledger_md 未使用 led.version")

        broken = os.path.join(tmp, "broken", "project-journal")
        run(["init", "--root", broken, "--project", "Broken"])
        csvp = os.path.join(broken, "metrics", "metrics.csv")
        os.remove(csvp)
        os.makedirs(csvp, exist_ok=True)
        rc, out = run(["metric", "--root", broken, "--name", "x", "--value", "1"], env=env)
        led = json.loads(r(os.path.join(ledger, "ledger.json"))) if os.path.isfile(os.path.join(ledger, "ledger.json")) else {"entries": []}
        crash_logged = any("崩溃" in (e.get("title") or "") for e in led.get("entries", []))
        check("命令崩溃时自动记录到迭代台账（exit=3）", rc == 3 and crash_logged, "rc=%s logged=%s" % (rc, crash_logged))

        # ---- 系统性评估回归用例（EV-0025 ~ EV-0033）----
        ex = os.path.join(tmp, "extra", "project-journal")
        run(["init", "--root", ex, "--project", "Extra", "--success", "s", "--stop-loss", "x"], env=env)
        exb = os.path.join(tmp, "extra", "body.md")
        w(exb, "正文内容\n")
        lcsv = os.path.join(ex, "metrics", "ledger.csv")

        # EV-0025：非法金额当场拒绝、不落盘；历史脏数据也不让 review 崩溃
        rc, out = run(["ledger", "--root", ex, "--kind", "cost", "--amount", "abc"], env=env)
        check("ledger 拒绝非数值金额且不落盘（EV-0025）",
              rc != 0 and "--amount" in out and len(r(lcsv).strip().splitlines()) == 1, out[-200:])
        with open(lcsv, "a", encoding="utf-8", newline="") as f:
            f.write("2026-12-20,cost,abc,USD,dirty,\n")
        rc, out = run(["review", "--root", ex, "--period", "weekly", "--date", "2026-12-20", "--force"], env=env)
        check("review 遇到非数值金额不崩溃（EV-0025）", rc == 0 and "[CRASH]" not in out, out[-300:])

        # EV-0026：收入中文写法归为 income；未知 kind 报错且不落盘
        rc, out = run(["ledger", "--root", ex, "--kind", "收入", "--amount", "50", "--date", "2026-12-20"], env=env)
        lrows = r(lcsv).strip().splitlines()
        rc2, out2 = run(["ledger", "--root", ex, "--kind", "乱写", "--amount", "10"], env=env)
        check("ledger 收入写法记为 income、未知 kind 被拒绝（EV-0026）",
              rc == 0 and any(l.startswith("2026-12-20,income,50,") for l in lrows)
              and rc2 != 0 and "--kind" in out2 and len(r(lcsv).strip().splitlines()) == len(lrows),
              out[-160:] + " || " + out2[-160:])

        # EV-0027 / EV-0028：复盘指标表单位与期初期末、latest 按日期取值
        mt = os.path.join(tmp, "rev", "project-journal")
        run(["init", "--root", mt, "--project", "Rev", "--success", "s", "--stop-loss", "x"], env=env)
        run(["metric", "--root", mt, "--name", "粉丝数", "--value", "120", "--unit", "人", "--date", "2026-12-19"], env=env)
        run(["metric", "--root", mt, "--name", "收入", "--value", "88", "--unit", "元", "--date", "2026-12-20"], env=env)
        run(["metric", "--root", mt, "--name", "粉丝数", "--value", "100", "--unit", "人", "--date", "2026-12-15"], env=env)
        run(["metric", "--root", mt, "--name", "MRR", "--value", "10", "--unit", "USD", "--date", "2026-12-15"], env=env)
        run(["metric", "--root", mt, "--name", "MRR", "--value", "5", "--unit", "USD", "--date", "2026-12-01"], env=env)
        run(["review", "--root", mt, "--period", "weekly", "--date", "2026-12-20", "--force"], env=env)
        rv = r(os.path.join(mt, "reviews", "weekly-2026-W51.md"))
        check("review 指标变化表按指标取单位并按日期取期初期末（EV-0027）",
              "| 粉丝数 | 100 | 120 | 人 |" in rv and "| 收入 | 88 | 88 | 元 |" in rv,
              [l for l in rv.splitlines() if l.startswith("| ")][:8])
        rc, out = run(["status", "--root", mt, "--json"], env=env)
        try:
            sj2 = json.loads(out)
        except Exception:
            sj2 = {}
        check("最新指标按日期取值，补录旧数据不回退（EV-0028）",
              (sj2.get("latest_metrics") or {}).get("MRR") == "10",
              (sj2.get("latest_metrics") or {}).get("MRR"))

        # EV-0029：sanitize 替换文字含反斜杠（Windows 路径）时不崩溃，按字面量替换
        with open(os.path.join(ex, "sanitize.txt"), "a", encoding="utf-8", newline="\n") as f:
            f.write("沙盒项目 => D:\\data\\secret\n")
        w(exb, "关于沙盒项目的正文\n")
        run(["add", "--root", ex, "--type", "insight", "--title", "沙盒项目认知",
             "--body-file", exb, "--date", "2026-12-20"], env=env)
        rc, out = run(["publish", "--root", ex, "--date", "2026-12-20"], env=env)
        csx = r(os.path.join(ex, "publish", "2026-12-20", "CASE-STUDY.md"))
        check("publish 脱敏替换文字含反斜杠不崩溃且按字面量替换（EV-0029）",
              rc == 0 and "[CRASH]" not in out and "D:\\data\\secret" in csx, out[-300:])

        # EV-0030：--date 非法日期当场报错，不落盘、不崩溃
        rc, out = run(["metric", "--root", ex, "--name", "x", "--value", "1", "--date", "2026-13-01"], env=env)
        rc2, out2 = run(["review", "--root", ex, "--date", "2026-02-30", "--force"], env=env)
        check("--date 非法日期当场报错且不崩溃、不落盘（EV-0030）",
              rc not in (0, 3) and "--date" in out and rc2 not in (0, 3) and "[CRASH]" not in out2
              and not os.path.isfile(os.path.join(ex, "journal", "2026-13-01.md")),
              out[-160:] + " || " + out2[-160:])

        # EV-0031：记录 ID 大小写不敏感
        rc, out = run(["add", "--root", ex, "--type", "decision", "--title", "大小写测试",
                       "--id", "ADR-0001", "--body-file", exb, "--date", "2026-12-20"], env=env)
        rc2, out2 = run(["update", "--root", ex, "--id", "adr-0001", "--status", "proposed",
                         "--date", "2026-12-20"], env=env)
        dr = r(os.path.join(ex, "records", "decisions", "ADR-0001-record.md"))
        check("记录 ID 大小写不敏感（EV-0031）", rc == 0 and rc2 == 0 and "status: proposed" in dr, out2[-200:])

        # EV-0032：add experiment 保留 --status 到 experiments.csv
        run(["add", "--root", ex, "--type", "experiment", "--title", "已完成实验", "--status", "done",
             "--body-file", exb, "--date", "2026-12-20"], env=env)
        ecsv = r(os.path.join(ex, "metrics", "experiments.csv"))
        check("add experiment 保留 --status 到 experiments.csv（EV-0032）",
              ",已完成实验,done," in ecsv, ecsv[-200:])

        # EV-0033：health 只统计 .md 日记文件
        hx = os.path.join(tmp, "hx")
        hroot = os.path.join(hx, "project-journal")
        run(["init", "--root", hroot, "--project", "Hx", "--success", "s", "--stop-loss", "x"], env=env)
        run(["metric", "--root", hroot, "--name", "x", "--value", "1", "--date", "2026-12-20"], env=env)
        w(os.path.join(hroot, "journal", "notes.txt"), "x\n")
        rc, out = run(["health", "--root", hx, "--json"], env=env)
        try:
            hrows = json.loads(out)
        except Exception:
            hrows = []
        check("health 只统计 .md 日记文件（EV-0033）",
              rc == 0 and len(hrows) == 1 and hrows[0].get("journal_days") == 1 and hrows[0].get("entries") == 1,
              out[-240:])

        rc, out = run(["doctor"], env=env)
        check("doctor 自检通过", rc == 0, out[-400:])

        m = json.loads(r(os.path.join(SKILL_DIR, "manifest.json")))
        ch = r(os.path.join(SKILL_DIR, "CHANGELOG.md"))
        mtop = re.search(r"^##\s*\[([0-9]+\.[0-9]+\.[0-9]+)\]", ch, re.M)
        check("manifest 与 CHANGELOG 版本一致",
              bool(mtop) and mtop.group(1) == m.get("version"),
              "manifest=%s changelog=%s" % (m.get("version"), mtop.group(1) if mtop else None))
    finally:
        if not keep:
            shutil.rmtree(tmp, ignore_errors=True)
        else:
            print("保留临时目录：" + tmp)

    failed = [n for n, ok in RESULTS if not ok]
    print("")
    print("自测结果：%d/%d 通过" % (len(RESULTS) - len(failed), len(RESULTS)))
    if failed:
        print("失败项：")
        for n in failed:
            print("  - " + n)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
