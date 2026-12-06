"""Validate KU sources and generate Sphinx pages. Run from repository root."""
import json
import re
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]

def load_units():
    schema = json.loads((ROOT / "schemas/knowledge-unit.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    units = {}
    for path in sorted((ROOT / "knowledge").rglob("*.md")):
        if path.name == "README.md":
            continue
        raw = path.read_text(encoding="utf-8")
        if not raw.startswith("---\n"):
            raise ValueError(f"No metadata: {path}")
        _, front, body = raw.split("---", 2)
        meta = yaml.safe_load(front)
        validator.validate(meta)
        if meta["id"] in units:
            raise ValueError(f"Duplicate ID: {meta['id']}")
        units[meta["id"]] = (meta, body.strip())
    registry = yaml.safe_load((ROOT / "registry/sources.yaml").read_text(encoding="utf-8"))["sources"]
    sources = {s["id"]: s for s in registry}
    if len(sources) != len(registry):
        raise ValueError("Duplicate source ID")
    for key, (meta, _) in units.items():
        targets = meta["prerequisites"] + [r["target"] for r in meta["relations"]]
        if key in targets or set(targets) - units.keys():
            raise ValueError(f"Invalid references: {key}")
        if set(meta["sources"]) - sources.keys():
            raise ValueError(f"Unknown source: {key}")
        if meta["editorial_status"] == "published" and any(
            units[t][0]["editorial_status"] != "published" for t in targets
        ):
            raise ValueError(f"Published KU depends on unpublished KU: {key}")
    def visit(key, stack, done):
        if key in stack:
            raise ValueError(f"Circular prerequisite: {key}")
        if key in done:
            return
        for target in units[key][0]["prerequisites"]:
            visit(target, stack | {key}, done)
        done.add(key)
    done = set()
    for key in units:
        visit(key, set(), done)
    return units, sources

def generate(preview=False):
    units, sources = load_units()
    selected = {k:v for k,v in units.items() if preview or v[0]["editorial_status"] == "published"}
    out = ROOT / "site" / "generated"
    out.mkdir(parents=True, exist_ok=True)
    for path in out.glob("*.md"):
        path.unlink()
    taxonomy = yaml.safe_load((ROOT / "architecture/taxonomy.yaml").read_text(encoding="utf-8"))["domains"]
    def link(key):
        return f"[{selected[key][0]['title']}]({key}.md)"
    index = ["# 知識一覧", "", "試作・未検証の知識を含むプレビューです。" if preview else "公開認定済みの知識のみ表示します。", ""]
    if selected:
        index += ["\x60\x60\x60{toctree}", ":hidden:", ""] + list(sorted(selected)) + ["\x60\x60\x60", ""]
    for domain, name in taxonomy.items():
        group = [k for k,(m,_) in selected.items() if domain in m["domains"]]
        if group:
            index += [f"## {name}", ""] + [f"- {link(k)}" for k in sorted(group)] + [""]
    (out / "index.md").write_text("\n".join(index)+"\n", encoding="utf-8")
    for key,(meta,body) in selected.items():
        status = "公開認定済み" if meta["editorial_status"] == "published" else "未検証のドラフト（正式公開前）"
        heading, _, rest = body.partition("\n")
        page = [heading, "", f"**{status}** | {meta['title_en']} | {key}", "", "別名: "+(", ".join(meta["aliases"]) or "なし"), "", rest, "", "## 前提・関連知識", ""]
        page += [f"- 前提: {link(t)}" for t in meta["prerequisites"] if t in selected]
        for rel in meta["relations"]:
            if rel["target"] in selected:
                page.append(f"- {rel['type']}: {link(rel['target'])}"+(f" — {rel['condition']}" if "condition" in rel else ""))
        for other,(om,_) in selected.items():
            if key in om["prerequisites"]:
                page.append(f"- 応用先（前提として参照）: {link(other)}")
            for r in om["relations"]:
                if r["target"] == key and r["type"] in {"related_to","contrasts_with","equivalent_under","generalizes","special_case_of"}:
                    inverse = {"generalizes":"special_case_of","special_case_of":"generalizes"}.get(r["type"],r["type"])
                    page.append(f"- {inverse}（逆参照）: {link(other)}"+(f" — {r['condition']}" if "condition" in r else ""))
        page += ["", "## 参考文献・確認状態", ""]
        for sid in meta["sources"]:
            s = sources[sid]
            page.append(f"- {', '.join(s['authors'])} ({s['year']}), [{s['title']}]({s['url']})")
        page += ["", f"最終確認日: {meta['last_verified'] or '未確認'}", ""]
        (out / f"{key}.md").write_text("\n".join(page), encoding="utf-8")
    print(f"Validated {len(units)} KU; generated {len(selected)} pages (preview={preview})")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    generate(parser.parse_args().preview)
