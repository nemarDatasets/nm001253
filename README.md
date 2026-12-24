# Data accompanying: Ásgeirsson, Á.G. & Nieuwenhuis, S. (2017). No arousal-biased competition in focused visuospatial attention. Cognition, 168, 191-204.

BIDS (raw) EEG dataset: 6 BioSemi BDF recordings from 6 participants, 8.8 hours in total (measured from the file headers), 256 Hz, 73 channels per recording. It covers Experiment 1B of the article only.

## Source
Asgeirsson, A., Nieuwenhuis, S. "Data accompanying: Ásgeirsson, Á.G. & Nieuwenhuis, S. (2017). No arousal-biased competition in focused visuospatial attention. Cognition, 168, 191-204." figshare, version 2, DOI 10.6084/m9.figshare.5170567.v2, https://figshare.com/articles/dataset/Data_accompanying_sgeirsson_G_Nieuwenhuis_S_in_press_No_arousal-biased_competition_in_focused_visuospatial_attention_Cognition_/5170567/2. Licence CC-BY-4.0 (DataCite rights of the DOI). Article: https://doi.org/10.1016/j.cognition.2017.07.001 (accepted manuscript: https://hdl.handle.net/1887/73449).

## Experiment 1B
Six participants (5 female, aged 21-24) performed a letter identification task preceded by emotionally arousing or neutral pictures, with a short (1200 ms) or long (1800 ms) interval. The article analyses channels CP1, CPz and CP2.

## Labels
`sub-2`..`sub-7` are the upstream participant numbers. The upstream DATA readme states that participant 1 was used to test the setup and was not included. The files include practice trials, which the authors excluded from analysis. No participant-level demographics are released.

## Channels
64 scalp EEG channels, `EXG1`/`EXG2` horizontal EOG, `EXG3`/`EXG4` vertical EOG, `EXG5`-`EXG8` external channels without a per-channel description upstream, and the BioSemi `Status` trigger channel. The upstream DATA readme states that channel F5 was switched with Pz because of a faulty electrode; channel names are left as stored in the files.

## Trigger codes (Status channel)
From the upstream DATA readme. At the start of each trial: 1 = target alone, 2 = homogeneous distractors, 3 = salient distractor. At target appearance: "11 = short SOA neutral; 12 = short SOA, unpleasant; 13 = short SOA, pleasant; 21 = short SOA neutral; 22 = long SOA, unpleasant; 23 = long SOA, pleasant." (quoted as written; code 21 is described as "short SOA" upstream). `*_events.tsv` list the triggers read from the low 8 bits of the `Status` channel; `task-pa_events.json` gives the code key.

## Trigger codes checked against the task logs (added in 1.0.3)
The authors' Experiment 1B task logs (`Exp1B_data/<participant>/PhasicArousal_TVA-_*.txt` in `EEG_DATA.zip` of the figshare record, 576 trials per participant) give each trial's `soa` (0.7 or 1.3 s), `picCategory` (the DATA readme's coding: -1 unpleasant, 0 neutral, 1 pleasant) and `condition`. Compared with `*_events.tsv`, in all 6 recordings:
- Each trial has two markers. The 11-23 marker comes first, and the 1-3 marker follows it 1.5 s + `soa` later (within 7 ms). The 1-3 marker after it equals the trial's `condition` in 3282 of 3282 trials, the 1-3 marker before it in 1352 of 3282.
- Tens digit: 1 for `soa` 0.7 s, 2 for `soa` 1.3 s (21 = long SOA, neutral).
- Units digit: 1 neutral, 2 pleasant, 3 unpleasant picture. The key quoted above (2 unpleasant, 3 pleasant) matches the neutral trials only.

Read with the DATA readme (one marker at trial start, one at target appearance), the 11-23 marker is at the trial start and the 1-3 marker at the target's appearance. `task-pa_events.json` gives this key. `sub-2`'s recording holds the last 402 of its 576 logged trials. Receipt: `code/receipts/2026-12-24_trigger-code-key.md`.

## Conversion
BDF files are copied without filtering, resampling or channel removal; only the header date, patient and recording fields were anonymised. Behavioural and eye tracking data (Experiments 1A, 2, 3A, 3B), the presentation logs and the DATA readme document are not included.

## Ethics
From the article (General Method): "The study was approved by the Ethics Committee of the Institute of Psychology at Leiden University (CEP number 9501177439)."

## Licence
CC-BY-4.0 (see `LICENSE`).
