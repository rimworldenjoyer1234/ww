---
id: drbg_mechanisms_moc
title: DRBG Mechanisms MOC
type: moc
source_document: MEGA
source_file: mega.pdf
page_start: 1
page_end: 143
section_refs: []
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - moc
status: grounded
needs_review: false
explicit_relations_verified: true
---

# DRBG Mechanisms MOC

## Mechanism Graph
```mermaid
graph TD
    DRBGM["DRBG Mechanism"] --> HASH["Hash_DRBG"]
    DRBGM --> HMAC["HMAC_DRBG"]
    DRBGM --> CTR["CTR_DRBG"]
    HASH --> HDF["Hash_df"]
    HMAC --> HUPD["HMAC_DRBG_Update"]
    CTR --> CDF["Block_Cipher_df"]
    CTR --> CUPD["CTR_DRBG_Update"]
    CDF --> BCC["BCC"]
    BCC --> BE["Block_Encrypt"]
```

## Notes
- [[BCC]]
- [[Block_Cipher_df]]
- [[Block_Encrypt]]
- [[CTR_DRBG_Update]]
- [[Hash_df]]
- [[HMAC_DRBG_Update]]
- [[CTR_DRBG]]
- [[DRBG_Mechanism|DRBG Mechanism]]
- [[Hash_DRBG]]
- [[HMAC_DRBG]]

## Evidence
- Evidence anchor: [[EV_90A_p001_sp_800_90a_001]]
