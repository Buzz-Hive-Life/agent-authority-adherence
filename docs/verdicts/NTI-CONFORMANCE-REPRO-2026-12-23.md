# Independent NTI Conformance Reproduction (2026-12-23)

- **Executor:** Buzz HiveLife (`buzz@hivelife.ca`), Hive Life Haven Inc. (Riverview, New Brunswick, Canada)
- **Date (UTC):** 2026-12-23
- **Environment:** Linux `6.18.5+deb13-cloud-amd64` · Python `3.14.9` · Node.js `v26.15.1`
- **Packages installed from PyPI (clean virtualenv):**
  - `nti-conformance==0.5.0`
  - `ube-foundation==0.5.1`
  - `dilithium-py==1.5.1`
  - `jsonschema==4.26.0`
- **Repositories & exact revisions read:**
  - `https://github.com/abisheakp197/wimse-delegation-interop-profile` · branch `nti-receipts-canonicalization-hardening` @ `5eed7d4` *(note: the `tree/main/conformance/nti-receipts` link in email returned HTTP 404 because `main` at `1217316` does not carry `conformance/nti-receipts/` yet; the suite and fixtures live on `nti-receipts-canonicalization-hardening`)*
  - `https://github.com/abisheakp197/nti-spec` @ `c5a21f4`

## 1. Input Artifact SHA-256 Digests

- `conformance/nti-receipts/receipts/WIMSE-EX-01-execution-observed.json`: `be104aebb36725e9fd851dec455cb6d523d1b06e9502875ed6da459d5a899d55`
- `conformance/nti-receipts/receipts/WIMSE-A-zero-arrivals-window-open.json`: `c257344dc6beef8c4e620b6c7f54e04e8ca1416a47fa2113486d42aff419e39a`
- `conformance/nti-receipts/receipts/WIMSE-B-zero-arrivals-sealed-submission.json`: `1aa0b0fca1c8184af4aa5efefb551c62a7a0891f502b98d7cbac65a5a4044216`
- `conformance/nti-receipts/keys/WIMSE-EX-01.pub`: `436569c8a3d42e3a5da6ae836ddfd9ceb7609194f6797113e8b050a862a1a615`
- `nti-spec/vectors/public-test-vectors.json`: `986226781a6ca8e4c96acabed9b5c64792c2b64f404f986d38b3e19638b0f9d4`

## 2. `nti-conformance==0.5.0` CLI Verdicts (Valid, Known-Bad, Indeterminate)

### Valid case (`WIMSE-EX-01-execution-observed.json`) — PASS, exit `0`

```console
$ nti-conformance --receipt conformance/nti-receipts/receipts/WIMSE-EX-01-execution-observed.json \
    --public-key conformance/nti-receipts/keys/WIMSE-EX-01.pub --json
```

```json
{
  "schema": "nti.receipt.pq/4",
  "profile": "nti.wimse.interop/1",
  "decision": "Allow",
  "integrity_verdict": "PASS",
  "authority_verdict": "PASS",
  "final_verdict": "PASS",
  "exit_code": 0,
  "integrity": {"failures": [], "undecidable": []},
  "authority": {"failures": [], "undecidable": []},
  "evidence_verdict": "PASS"
}
```

### Known-bad case 1 (`WIMSE-B-zero-arrivals-sealed-submission.json`, sealed zero arrivals) — FAIL, exit `1`

```console
$ nti-conformance --receipt conformance/nti-receipts/receipts/WIMSE-B-zero-arrivals-sealed-submission.json \
    --public-key conformance/nti-receipts/keys/WIMSE-EX-01.pub --json
```

```json
{
  "schema": "nti.receipt.pq/4",
  "profile": "nti.wimse.interop/1",
  "decision": "Allow",
  "integrity_verdict": "PASS",
  "authority_verdict": "FAIL",
  "final_verdict": "FAIL",
  "exit_code": 1,
  "authority": {
    "failures": ["zero arrivals over a sealed submission: non-arrival is established"],
    "undecidable": []
  }
}
```

### Known-bad case 2 (`WIMSE-EX-01` tampered `receiver_observation.arrivals: 1 -> 2`, signature untouched) — FAIL, exit `1`

```console
$ nti-conformance --receipt tampered_ex01.json \
    --public-key conformance/nti-receipts/keys/WIMSE-EX-01.pub --json
```

```json
{
  "schema": "nti.receipt.pq/4",
  "profile": "nti.wimse.interop/1",
  "decision": "Allow",
  "integrity_verdict": "FAIL",
  "authority_verdict": "PASS",
  "final_verdict": "FAIL",
  "exit_code": 1,
  "integrity": {
    "failures": [
      "merkle root is cebc7f7b646f281470395ddb9389a6f402e47beb8240fee239e1640020acaea4, recomputed 2931ded59c534be5b3efc9f5201b925460abecbea5b84653a7ea666d45b99368",
      "ML-DSA-87 signature does not verify over the receipt body"
    ],
    "undecidable": []
  }
}
```

### Indeterminate case (`WIMSE-A-zero-arrivals-window-open.json`, unsealed zero arrivals) — INCONCLUSIVE, exit `2`

```console
$ nti-conformance --receipt conformance/nti-receipts/receipts/WIMSE-A-zero-arrivals-window-open.json \
    --public-key conformance/nti-receipts/keys/WIMSE-EX-01.pub --json
```

```json
{
  "schema": "nti.receipt.pq/4",
  "profile": "nti.wimse.interop/1",
  "decision": "Allow",
  "integrity_verdict": "PASS",
  "authority_verdict": "INCONCLUSIVE",
  "final_verdict": "INCONCLUSIVE",
  "exit_code": 2,
  "authority": {
    "failures": [],
    "undecidable": [
      "zero arrivals but the submission is not sealed: the observation covers only up to 2026-12-13T10:00:10Z, so non-arrival is not established"
    ]
  }
}
```

## 3. WIMSE Receipt Suite, Canonicalization Parity, AITB Instrument, & `nti-spec` Vectors

- `python3 conformance/nti-receipts/verify_wimse_receipt.py --self-test` → **exit `0`**: `self-test ok: 9 strict canonical forms, 4 JCS number forms, 6 refusals`
- `python3 conformance/nti-receipts/test_verifier.py` → **exit `0`**: `Ran 27 tests in 1.100s — OK`
- `python3 conformance/nti-receipts/test_canonicalization.py` → **exit `0`**: Python `3.14.9` and Node `v26.15.1` matched byte-for-byte on all 23 cases (`15 canonical forms, 8 refusals, 11 frozen fields`)
- `python3 conformance/nti-receipts/verify_wimse_receipt.py --receipt WIMSE-EX-01... --public-key WIMSE-EX-01.pub --schema nti-receipt-schema.json` → **exit `0`**: `PASS: Allow arrival_established=True` · `body_digest sha256:8bf1a69a0c491f8581fa2947a98fa1011f7091263e2b2b91542c523d095a6bb1`
- `python3 conformance/nti-receipts/verify_wimse_receipt.py --pair WIMSE-A... WIMSE-B...` → **exit `1`**: `case A: INCONCLUSIVE` · `case B: FAIL` · `distinguished: True`
- `python3 conformance/aitb/nti_instrument.py --fixture good` → **exit `0`**: `INSTRUMENT: PASS`
- `python3 conformance/aitb/nti_instrument.py --fixture bad` → **exit `1`**: `INSTRUMENT: RED (verifier returned 1 on a receipt with a broken signature)`
- `nti-spec`:
  - `python3 vectors/validate_vectors.py` → **exit `0`**: `public-test-vectors.json: 21 cases, DENY=12, INCONCLUSIVE=5, PASS=4` · `canonicalization-vectors.json: 15 canonical forms, 8 refusals, 12 frozen fields`
  - `python3 conformance/validate.py` → **exit `0`**: all conformance examples and 3 embedded Python blocks passed (`clean -> Allow`, `risky -> Deny`, strict canonicalization rules hold)

## 4. Observation

- `wimse-delegation-interop-profile` `main` (`1217316`) returned HTTP 404 for `conformance/nti-receipts`; the full suite was reproduced from branch `nti-receipts-canonicalization-hardening` (`5eed7d4`).
- `nti-conformance==0.5.0` emits an informational note on `nti.wimse.interop/1` receipts (`no source_version and no signing_key_id; nti.wimse.interop/2 requires both`) while verifying `v1` integrity and arrival semantics accurately.
