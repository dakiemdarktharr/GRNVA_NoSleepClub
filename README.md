# LeakLedger · NoSleepClub

An independent student project concept for [GREENOVA Challenge 2027 · BSR04](https://greenova.tdtu.vn/bai-toan/bsr04). No endorsement or field validation is implied.

**Question** — Can a mobile maintenance record help a new shift distinguish a reported compressed-air leak, a repair and an independently checked outcome?

This starter models one synthetic case at a time. Run `python ledger.py` and `python -m unittest -v` with Python 3.10+. No packages, credentials or external services required.

| Input | Expected outcome |
|---|---|
| Repair logged | Pending recheck |
| Failed recheck | Reopened |
| Passing recheck by another actor with an evidence reference | Verified |
| Repeated event ID with identical contents | No change |
| Conflicting ID or stale revision | Rejected for review |

The proposal builds on the [U.S. DOE leak management cycle](https://www.energy.gov/sites/prod/files/2014/05/f16/compressed_air3.pdf). Independent checks and revision rules are design hypotheses. The example trusts synthetic actor labels and evidence references. It does not authenticate people, validate measurements, detect leaks or calculate energy savings.

Next milestones include mobile entry, central storage, searchable history, offline reconciliation and a timed comparison with paper and digital forms. No live plant connection. Keep private records, recordings, submissions and third-party materials out of this repository.
