import argparse,hashlib,json
from pathlib import Path

def validate(root):
    root=Path(root);m=json.loads((root/"manifest.json").read_text());apps=[json.loads(x) for x in (root/"applications.jsonl").read_text().splitlines()];docs=[json.loads(x) for x in (root/"documents.jsonl").read_text().splitlines()]
    for name,digest in m["hashes"].items(): assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
    for d in docs:
        assert hashlib.sha256((root/d["path"]).read_bytes()).hexdigest()==d["sha256"]
        assert d["is_synthetic"]
    for s in ["train","validation","test"]:
        others=[a for a in apps if a["split"]!=s];subset=[a for a in apps if a["split"]==s]
        assert not ({a["institution_id"] for a in subset}&{a["institution_id"] for a in others})
        assert not ({a["template_id"] for a in subset}&{a["template_id"] for a in others})
        assert not ({d["sha256"] for d in docs if d["split"]==s}&{d["sha256"] for d in docs if d["split"]!=s})
        assert not ({ref for a in subset for ref in a["registry"]}&{ref for a in others for ref in a["registry"]})
    return {"status":"PASS","cases":len(apps),"documents":len(docs),"template_entity_hash_reference_leakage":0,"manifest_sha256":hashlib.sha256((root/"manifest.json").read_bytes()).hexdigest()}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--dataset",default="data/generated");args=p.parse_args();print(json.dumps(validate(args.dataset),indent=2))
