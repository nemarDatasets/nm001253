# Data accompanying: Ásgeirsson, Á.G. & Nieuwenhuis, S. (2017). No arousal-biased competition in focused visuospatial attention. Cognition, 168, 191-204.

BIDS (raw) EEG dataset: 6 BioSemi BDF recordings from 6 participants, 8.8 hours in total (measured from the file headers), 256 Hz, 73 channels per recording. It covers Experiment 1B of the article only.

## Source
Asgeirsson, A., Nieuwenhuis, S. "Data accompanying: Ásgeirsson, Á.G. & Nieuwenhuis, S. (2017). No arousal-biased competition in focused visuospatial attention. Cognition, 168, 191-204." figshare, version 2, DOI 10.6084/m9.figshare.5170567.v2, https://figshare.com/articles/dataset/Data_accompanying_sgeirsson_G_Nieuwenhuis_S_in_press_No_arousal-biased_competition_in_focused_visuospatial_attention_Cognition_/5170567/2. Licence CC-BY-4.0 (DataCite rights of the DOI). Article: https://doi.org/10.1016/j.cognition.2017.07.001 (accepted manuscript: https://hdl.handle.net/1887/73449).

## Experiment 1B
Six participants (5 female, aged 21-24) performed a letter identification task preceded by emotionally arousing or neutral pictures, with a short (1200 ms) or long (1800 ms) interval. The article analyses channels CP1, CPz and CP2.

## Labels
`sub-2`..`sub-7` are the upstream participant numbers. The upstream DATA readme states that participant 1 was used to test the setup and was not included. The files include practice trials, which the authors excluded from analysis. No participant-level demographics are released.

## Channels
64 scalp EEG channels, `EXG1`/`EXG2` horizontal EOG, `EXG3`/`EXG4` vertical EOG, `EXG5`-`EXG8` external channels without a per-channel description upstream, and the BioSemi `Status` trigger channel. Channel names are left as stored in the files.

Only 17 of the 64 scalp channels carry EEG. The article states: "Recordings were limited to 17 scalp electrodes (F3, Fz, F4, C3, Cz, C4, CP3, CP1, CPz, CP2, CP4, P3, P1, Pz, P2, P4, Oz) and left and right mastoids." The other 47 scalp channels are present in the BDF files but hold only noise or flat signal, and are marked `bad` in `*_channels.tsv`. The upstream files do not say which external channels are the mastoids.

The upstream DATA readme states that channel F5 was switched with Pz because of a faulty electrode. In the files this is visible only in `sub-7`, where F5 carries EEG and Pz does not; there F5 is marked `good` and Pz `bad`. In `sub-3`, P1 is near-flat and marked `bad`. EXG7 and EXG8 are near-flat in all recordings and marked `bad`. These checks used six one-minute segments per recording.

## Trigger codes (Status channel)
From the upstream DATA readme. At the start of each trial: 1 = target alone, 2 = homogeneous distractors, 3 = salient distractor. At target appearance: "11 = short SOA neutral; 12 = short SOA, unpleasant; 13 = short SOA, pleasant; 21 = short SOA neutral; 22 = long SOA, unpleasant; 23 = long SOA, pleasant." (quoted as written; code 21 is described as "short SOA" upstream). `*_events.tsv` list the triggers read from the low 8 bits of the `Status` channel; `task-pa_events.json` gives the code key.

## Conversion
BDF files are copied without filtering, resampling or channel removal; only the header date, patient and recording fields were anonymised. Behavioural and eye tracking data (Experiments 1A, 2, 3A, 3B), the presentation logs and the DATA readme document are not included.

## Ethics
From the article (General Method): "The study was approved by the Ethics Committee of the Institute of Psychology at Leiden University (CEP number 9501177439)."

## Licence
CC-BY-4.0 (see `LICENSE`).
