[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001686-blue)](https://doi.org/10.82901/nemar.nm001686)

# Time-based prospective memory task

Raw 128-channel EEG (EGI net, EEGLAB .set/.fdt files) from 24 participants performing a time-based prospective memory task, converted to BIDS without any signal processing.

All 48 files (24 .set and 24 .fdt, S01 to S24) of the Zenodo record https://doi.org/10.5281/zenodo.344878 are converted, one continuous recording per participant (sub-01 to sub-24 follow S01 to S24). Nothing in the record was left out. Total header-measured recording time is 12.55 h.

Task (from the record): a continuous one-back categorisation of words by semantic category, alone in the first part and together with a time-based prospective memory task (reset an on-screen clock every four minutes, with optional clock checks) in the second part. The record gives about 40 minutes of task; each file holds about 30 to 34 minutes. The task label is timebasedprospectivememory.

Recording details: 128 EEG channels (E1 to E128), 250 Hz sampling rate, common reference. The associated paper states that data were sampled at 250 Hz with an analog filter bandpass of 0.1 to 200 Hz on an EGI system with Netstation. The source files named the original acquisition files (S01_TBPM.raw etc.) and contain no EEGLAB processing history or ICA; the filtering, artifact removal and ICA described in the paper were part of its analysis and are not in these files as far as the files show. The stored low-pass limit of 125 Hz is the Nyquist frequency of the 250 Hz rate. Channel units are not documented upstream and are set to n/a in the channel tables.

Events are the markers stored in the files, written as trial_type labels without interpretation (for example resp, DCBL, TCBL, NCBL, TarC, NTaC, clck, chck, rest and their combinations). The record does not provide a key for these labels, so no condition meanings are assigned. The value column is a converter-assigned index and not a source trigger code.

The associated paper (Cruz G, Burgos P, Kilborn K, Evans JJ (2017), PLOS ONE 12(9): e0184037, https://doi.org/10.1371/journal.pone.0184037) reports 24 participants (13 females and 11 males) and states that all .set and .fdt files are available from this Zenodo record. Per-participant demographics are not provided, so participants.tsv lists labels only.

Ethics, quoted from the paper: “Ethical approval was obtained from the College of Science and Engineering Ethic Committee (CSE01307), and all participants provided informed consent prior to participation.”

Source: https://doi.org/10.5281/zenodo.344878 (Cruz, G., University of Glasgow, 2017). License: CC-BY-4.0.

Conversion note: the .set headers were edited only to point to the renamed .fdt files and to blank the local file path and free-text comment stored by the acquisition software (they named the original acquisition file and a personal computer path). Signal samples, channel labels and event lists are unchanged (sample, channel and event counts verified against the source).

## Per-event fields of the .set files (added in 1.0.1)

Besides `type`, `latency`, `urevent` and `duration`, the event structure (`EEG.event`) of every `.set` file has six numeric fields: `ClockCategory`, `ResetTime`, `ResetChunk`, `CheckTime`, `CheckChunk` and `CheckTimer`, the same in the source record's `S01.set`-`S24.set`. `*_events.tsv` gives them as six columns, one value per event, copied unchanged (whole numbers without a decimal part, other values at full double precision). The source record does not document them; it describes the clock resets and clock checks of the prospective memory task. Evidence: `code/receipts/2026-12-24_event-fields.md`.
