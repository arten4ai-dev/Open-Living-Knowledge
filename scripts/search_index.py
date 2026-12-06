"""Build client-side substring index from the validated source set."""
import argparse
import json
from build_knowledge import ROOT, load_units

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    units, _ = load_units()
    rows = []
    for key,(meta,body) in sorted(units.items()):
        if not args.preview and meta["editorial_status"] != "published":
            continue
        rows.append(dict(title=meta["title"], title_en=meta["title_en"],
                         status=meta["editorial_status"], url=f"generated/{key}.html",
                         search=" ".join([key,meta["title"],meta["title_en"],*meta["aliases"],body])))
    (ROOT / "site/_static/ku-index.json").write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
