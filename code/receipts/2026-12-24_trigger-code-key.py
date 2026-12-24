"""nm001253: Status trigger codes in events.tsv vs the authors' Experiment 1B task logs (receipt).

python receipt.py <nm001253 clone> <EEG_DATA/Exp1B_data folder of figshare 5170567 v2 EEG_DATA.zip>

Reads only the paths given. Prints per-recording counts, no signal values.
"""

import io
import subprocess
import sys
import zlib
from pathlib import Path

import numpy as np
import pandas as pd

clone, logs = Path(sys.argv[1]), Path(sys.argv[2])
CONDITION = {1, 2, 3}
SOA_VALENCE = {11, 12, 13, 21, 22, 23}
SOA_DIGIT = {0.7: 1, 1.3: 2}  # log `soa` (s) -> tens digit
# log picCategory (-1 unpleasant, 0 neutral, 1 pleasant) -> units digit
KEYS = {"DATA readme": {0: 1, -1: 2, 1: 3}, "alternative": {0: 1, 1: 2, -1: 3}}


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout


head = git("rev-parse", "origin/main").strip()
print("nm001253 main:", head)
print("\nlog files (CRC-32 as listed by `unzip -v EEG_DATA.zip`):")
rows, observed = [], []
for sub in range(2, 8):
    paths = sorted((logs / str(sub)).glob("PhasicArousal_TVA-_*.txt"))
    for p in paths:
        print(f"  {sub}/{p.name} {zlib.crc32(p.read_bytes()):08x}")
    log = pd.concat([pd.read_csv(p, sep=";") for p in paths], ignore_index=True)
    events = pd.read_csv(io.StringIO(git("show", f"{head}:sub-{sub}/eeg/sub-{sub}_task-pa_events.tsv")), sep="\t")
    codes, onsets = events.value.to_numpy(int), events.onset.to_numpy(float)
    assert set(codes) <= CONDITION | SOA_VALENCE, f"sub-{sub}: {set(codes)}"
    first = np.flatnonzero(np.isin(codes, list(SOA_VALENCE)))
    # the last len(log) 11-23 markers are aligned with the log rows (logs end with the recording)
    n = min(len(first), len(log))
    first, trials = first[-n:], log.iloc[-n:]
    after = codes[np.minimum(first + 1, len(codes) - 1)]
    before = codes[np.maximum(first - 1, 0)]
    tens, units = codes[first] // 10, codes[first] % 10
    lag = onsets[np.minimum(first + 1, len(codes) - 1)] - onsets[first]
    observed.append(pd.DataFrame({"code": codes[first], "soa": trials.soa.to_numpy(), "picCategory": trials.picCategory.to_numpy(),
                                  "next_code": after, "condition": trials.condition.to_numpy()}))
    rows.append((
        f"sub-{sub}", len(events), len(log), n, len(log) - n,
        int((tens == trials.soa.map(SOA_DIGIT).to_numpy()).sum()),
        *[int((units == trials.picCategory.map(key).to_numpy()).sum()) for key in KEYS.values()],
        int((after == trials.condition.to_numpy()).sum()), int((before == trials.condition.to_numpy()).sum()),
        f"{np.abs(lag - (1.5 + trials.soa.to_numpy())).max():.3f}",
    ))

head_row = ("recording", "events.tsv rows", "log trials", "11-23 markers aligned with log trials",
            "log trials before the recording", "tens digit = log SOA (0.7 s -> 1, 1.3 s -> 2)",
            "units digit = DATA readme key (1 neutral, 2 unpleasant, 3 pleasant)",
            "units digit = alternative key (1 neutral, 2 pleasant, 3 unpleasant)",
            "next marker (1-3) = log condition", "previous marker (1-3) = log condition",
            "max |(next marker onset - 11-23 onset) - (1.5 s + log SOA)| (s)")
print("\n| " + " | ".join(head_row) + " |\n|" + "---|" * len(head_row))
for row in rows:
    print("| " + " | ".join(str(v) for v in row) + " |")
observed = pd.concat(observed)
print("\nlog values of the aligned trials, per code (all recordings):")
print("| 11-23 code | log soa (s) | log picCategory | trials |\n|---|---|---|---|")
for (code, soa, pic), n in observed.groupby(["code", "soa", "picCategory"]).size().items():
    print(f"| {code} | {soa} | {pic} | {n} |")
print("\n| 1-3 code after the 11-23 marker | log condition | trials |\n|---|---|---|")
for (code, condition), n in observed.groupby(["next_code", "condition"]).size().items():
    print(f"| {code} | {condition} | {n} |")
print(f"\n{len(rows)} of 6 recordings checked")
