# events.tsv: the six per-event fields of the .set event structure

**Claim.** The event structure (`EEG.event`) of every `.set` file has six numeric fields (`ClockCategory`, `ResetTime`, `ResetChunk`, `CheckTime`, `CheckChunk`, `CheckTimer`) that `*_events.tsv` left out at `main`; this PR adds them as columns, copied unchanged.

**Source.**
- NEMAR nm001686 `main` `ed9e04b`: the 24 `*_eeg.set` (annexed; sha256 of each equals its annex key, fetched with nemar-py 0.4.0) and `*_events.tsv` (columns `onset`, `duration`, `trial_type`, `value`, `sample`).
- Zenodo record 344878 (https://doi.org/10.5281/zenodo.344878): `S01.set`-`S24.set`, md5 equal to the record's checksums (`sub-01`..`sub-24` follow `S01`..`S24`, as the README states).

**Method.** `2026-12-24_event-fields.py` reads `EEG.event` with scipy `loadmat` from the NEMAR `.set` and the source `.set`, checks that they are equal (all fields, all events), that the `events.tsv` rows are the `EEG.event` entries in order (`trial_type` = `type`), and counts the `events.tsv` cells of the six columns that equal the `.set` value (parsed as float). The columns were written from the NEMAR `.set` files in the same order: whole numbers without a decimal part, other values as the shortest decimal that round-trips the double. No field values are printed.

**Result** (at this PR's head; per-recording table in the script output): in 24 of 24 recordings the NEMAR event structure equals the source `.set` and carries the six fields; `events.tsv` rows = `EEG.event` in order (58787 events); 352722 of 352722 cells of the six columns equal `EEG.event`. `task-timebasedprospectivememory_events.json` describes the six columns.

**Coverage.** 24 of 24 recordings, 58787 of 58787 events, 6 of 6 fields.
