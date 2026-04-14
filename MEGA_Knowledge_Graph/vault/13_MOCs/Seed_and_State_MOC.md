---
id: seed_and_state_moc
title: Seed and State MOC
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

# Seed and State MOC

## Seed and State Graph
```mermaid
graph TD
    RS["Randomness Source"] --> EI["Entropy Input"]
    EI --> SEED["Seed"]
    NONCE["Nonce"] --> SEED
    PS["Personalization String"] --> SEED
    SEED --> IS["Internal State"]
    IS --> WS["Working State"]
```

## Notes
- [[Distributed_DRBG_Mechanism_Sub-Boundary|Distributed DRBG Mechanism Sub-Boundary]]
- [[DRBG_Mechanism_Boundary|DRBG Mechanism Boundary]]
- [[Randomness_Source|Randomness Source]]
- [[09_Standards_and_References/SP_800-90A/Fresh_Entropy|Fresh Entropy]]
- [[Secure_Channel|Secure Channel]]
- [[09_Standards_and_References/SP_800-90A/Seed|Seed]]
- [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]]
- [[Seed_Period|Seed Period]]
- [[09_Standards_and_References/SP_800-90A/Seedlife|Seedlife]]
- [[09_Standards_and_References/SP_800-90A/Additional_Input|Additional Input]]
- [[Entropy_Input|Entropy Input]]
- [[Nonce]]
- [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]]
- [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]]
- [[Working_State|Working State]]

## Evidence
- Evidence anchor: [[EV_90A_p001_sp_800_90a_001]]
