"""nm001686 events.tsv vs the event structure of the .set files and of Zenodo 344878 (receipt).

python 2026-12-24_event-fields.py <nm001686 clone> <annexed .set, same layout> <Zenodo 344878 dir: record.json, files/>

Reads only the three paths given. Prints file checks and equality counts; no field values.
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io

clone, data, zenodo = (Path(p) for p in sys.argv[1:4])
FIELDS = ["ClockCategory", "ResetTime", "ResetChunk", "CheckTime", "CheckChunk", "CheckTimer"]


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout


def events(path: Path) -> np.ndarray:
    return scipy.io.loadmat(path, squeeze_me=True, struct_as_record=False)["EEG"].event


md5 = {f["key"]: f["checksum"] for f in json.loads((zenodo / "record.json").read_text())["files"]}
print("nm001686 HEAD:", git("rev-parse", "HEAD").strip())
print("scipy", scipy.__version__, "pandas", pd.__version__)
rows = []
sets = sorted(p for p in git("ls-files").splitlines() if p.endswith("_eeg.set"))
for rel in sets:
    sub = rel.split("/")[0]
    key = git("cat-file", "-p", f"HEAD:{rel}").strip().rsplit("/", 1)[-1]
    blob = (data / rel).read_bytes()
    key_ok = key.split(".")[0] == f"SHA256E-s{len(blob)}--{hashlib.sha256(blob).hexdigest()}"
    source = zenodo / "files" / f"S{sub.removeprefix('sub-')}.set"  # README: sub-01..24 follow S01..S24
    source_ok = f"md5:{hashlib.md5(source.read_bytes()).hexdigest()}" == md5[source.name]
    ours, theirs = events(data / rel), events(source)
    names = list(ours[0]._fieldnames)
    same_source = names == list(theirs[0]._fieldnames) and len(ours) == len(theirs) and all(
        getattr(a, f) == getattr(b, f) for a, b in zip(ours, theirs) for f in names
    )
    tsv = pd.read_csv(clone / rel.replace("_eeg.set", "_events.tsv"), sep="\t")
    aligned = len(tsv) == len(ours) and (tsv.trial_type.to_numpy() == np.array([e.type for e in ours])).all()
    present = [f for f in FIELDS if f in tsv.columns]
    equal = sum(int((tsv[f].to_numpy(float) == np.array([getattr(e, f) for e in ours], float)).sum()) for f in present)
    rows.append((sub, key_ok, f"{source.name}: {source_ok}", ", ".join(n for n in names if n not in ("type", "latency", "urevent", "duration")),
                 same_source, len(tsv), aligned, len(present), f"{equal} of {len(ours) * len(FIELDS)}"))

head = ("recording", ".set sha256 = annex key", "source .set md5 = record", "extra EEG.event fields in the NEMAR .set",
        "event structure equal to the source .set", "events.tsv rows", "rows = EEG.event in order (trial_type = type)",
        "of the 6 fields, columns in events.tsv", "events.tsv cells equal to EEG.event")
print(f"\n{len(sets)} of {len(sets)} recordings\n")
print("| " + " | ".join(head) + " |\n|" + "---|" * len(head))
for row in rows:
    print("| " + " | ".join(str(v) for v in row) + " |")
print("\nevents.json entries for the 6 fields:", [f for f in FIELDS if f in json.loads(git("show", "HEAD:task-timebasedprospectivememory_events.json"))])
