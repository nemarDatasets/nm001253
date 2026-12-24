# Receipt: trigger code key of task-pa_events.json checked against the authors' task logs

**Claim**: in each trial the 11-23 marker comes first and the 1-3 condition marker 1.5 s + SOA later; the tens digit is 1 for short and 2 for long SOA (21 = long SOA, neutral); the units digit is 1 neutral, 2 pleasant, 3 unpleasant.

**Source**
- NEMAR nm001253 `origin/main` `42a204fe1d713547ef755498bc92dad607def1cc`: the 6 `sub-*/eeg/sub-*_task-pa_events.tsv` (triggers from the low 8 bits of `Status`).
- figshare 10.6084/m9.figshare.5170567.v2, `EEG_DATA.zip`: the 24 Experiment 1B task logs `Exp1B_data/<participant>/PhasicArousal_TVA-_<participant>_<block>_<date>.txt` (participants 2-7, blocks 1-4) and `DATA readme.docx` (sha256 `53b3f2c2fd73a6df61616c511a7ab06493243ef399abc5a7ce3f97b686c88665`). The CRC-32 of each extracted log is printed below, for comparison with `unzip -v EEG_DATA.zip`; the zip itself was not re-read for this receipt.
- Log columns used: `soa` (0.7 or 1.3 s), `picCategory` (-1 unpleasant, 0 neutral, 1 pleasant, as the DATA readme codes `picture_category`) and `condition` (1 target alone, 2 homogeneous distractors, 3 salient distractor).

**Method** (`2026-12-24_trigger-code-key.py`, Python 3.12, NumPy, pandas; reads only the two paths given)
- The 4 logs of a participant are concatenated in block order. Its 11-23 markers in `events.tsv` are aligned with the log rows from the end (the logs end with the recording): the last `min(markers, log rows)` of each.
- For each aligned trial: the tens digit of the 11-23 code against the log `soa` (0.7 s -> 1, 1.3 s -> 2); its units digit against `picCategory` under the DATA readme key (1 neutral, 2 unpleasant, 3 pleasant) and the alternative key (1 neutral, 2 pleasant, 3 unpleasant); the 1-3 marker after it and the one before it against the log `condition`; and the time from the 11-23 marker to the next marker minus (1.5 s + `soa`).

**Result**

```
nm001253 main: 42a204fe1d713547ef755498bc92dad607def1cc

log files (CRC-32 as listed by `unzip -v EEG_DATA.zip`):
  2/PhasicArousal_TVA-_2_1_31-Mar-2016.txt 99e563c8
  2/PhasicArousal_TVA-_2_2_31-Mar-2016.txt 7ad5aa01
  2/PhasicArousal_TVA-_2_3_31-Mar-2016.txt b6a02244
  2/PhasicArousal_TVA-_2_4_31-Mar-2016.txt 14dad6f4
  3/PhasicArousal_TVA-_3_1_07-Apr-2016.txt 330be608
  3/PhasicArousal_TVA-_3_2_07-Apr-2016.txt 67a304ee
  3/PhasicArousal_TVA-_3_3_07-Apr-2016.txt e9a89d2f
  3/PhasicArousal_TVA-_3_4_07-Apr-2016.txt 6d0fdc6c
  4/PhasicArousal_TVA-_4_1_08-Apr-2016.txt d38d91cf
  4/PhasicArousal_TVA-_4_2_08-Apr-2016.txt 159f3b01
  4/PhasicArousal_TVA-_4_3_08-Apr-2016.txt dfda6955
  4/PhasicArousal_TVA-_4_4_08-Apr-2016.txt b3eea04a
  5/PhasicArousal_TVA-_5_1_18-Apr-2016.txt d33b20fb
  5/PhasicArousal_TVA-_5_2_18-Apr-2016.txt 5f5f1001
  5/PhasicArousal_TVA-_5_3_18-Apr-2016.txt c11dc05b
  5/PhasicArousal_TVA-_5_4_18-Apr-2016.txt 09028245
  6/PhasicArousal_TVA-_6_1_19-Apr-2016.txt 9d4b2dca
  6/PhasicArousal_TVA-_6_2_19-Apr-2016.txt a326a289
  6/PhasicArousal_TVA-_6_3_19-Apr-2016.txt 67c3e742
  6/PhasicArousal_TVA-_6_4_19-Apr-2016.txt 61055477
  7/PhasicArousal_TVA-_7_1_22-Apr-2016.txt c4e72dc0
  7/PhasicArousal_TVA-_7_2_22-Apr-2016.txt e42e442f
  7/PhasicArousal_TVA-_7_3_22-Apr-2016.txt fc39d7f3
  7/PhasicArousal_TVA-_7_4_22-Apr-2016.txt f84a16be

| recording | events.tsv rows | log trials | 11-23 markers aligned with log trials | log trials before the recording | tens digit = log SOA (0.7 s -> 1, 1.3 s -> 2) | units digit = DATA readme key (1 neutral, 2 unpleasant, 3 pleasant) | units digit = alternative key (1 neutral, 2 pleasant, 3 unpleasant) | next marker (1-3) = log condition | previous marker (1-3) = log condition | max |(next marker onset - 11-23 onset) - (1.5 s + log SOA)| (s) |
|---|---|---|---|---|---|---|---|---|---|---|
| sub-2 | 804 | 576 | 402 | 174 | 402 | 200 | 402 | 402 | 171 | 0.003 |
| sub-3 | 1152 | 576 | 576 | 0 | 576 | 288 | 576 | 576 | 248 | 0.005 |
| sub-4 | 1152 | 576 | 576 | 0 | 576 | 288 | 576 | 576 | 245 | 0.005 |
| sub-5 | 1152 | 576 | 576 | 0 | 576 | 288 | 576 | 576 | 230 | 0.005 |
| sub-6 | 1152 | 576 | 576 | 0 | 576 | 288 | 576 | 576 | 229 | 0.007 |
| sub-7 | 1152 | 576 | 576 | 0 | 576 | 288 | 576 | 576 | 229 | 0.005 |

log values of the aligned trials, per code (all recordings):
| 11-23 code | log soa (s) | log picCategory | trials |
|---|---|---|---|
| 11 | 0.7 | 0 | 828 |
| 12 | 0.7 | 1 | 389 |
| 13 | 0.7 | -1 | 423 |
| 21 | 1.3 | 0 | 812 |
| 22 | 1.3 | 1 | 431 |
| 23 | 1.3 | -1 | 399 |

| 1-3 code after the 11-23 marker | log condition | trials |
|---|---|---|
| 1 | 1 | 1826 |
| 2 | 2 | 731 |
| 3 | 3 | 725 |

6 of 6 recordings checked
```

Each 11-23 code occurs with a single (`soa`, `picCategory`) pair and each 1-3 code with a single `condition`, in all 3282 aligned trials. These are the `Levels` of `task-pa_events.json` at this head. `sub-2`: its recording holds the last 402 of its 576 logged trials.

**Coverage**: 6 of 6 recordings, 24 of 24 logs; every 11-23 marker in `events.tsv` is aligned with a log trial (3282 of 3282).

Run: `python code/receipts/2026-12-24_trigger-code-key.py <nm001253 clone> <EEG_DATA/Exp1B_data>`.
