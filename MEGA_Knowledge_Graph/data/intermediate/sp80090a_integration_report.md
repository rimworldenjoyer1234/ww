# SP 800-90A Integration Report

- Baseline graph without SP 800-90A nodes / edges: `1358` / `5760`
- Final graph nodes / edges: `1628` / `6653`
- New SP 800-90A nodes: `270`
- New edges touching SP 800-90A nodes: `893`
- SP 800-90A ↔ SP 800-90B mappings: `5`
- MEGA ↔ SP 800-90A mappings: `16`
- Unresolved ambiguities: `4`

## Intentionally Distinct Nodes
- SP 800-90A::Health Testing vs SP 800-90B::Health Tests
- SP 800-90A::Randomness Source vs SP 800-90B::Entropy Source
- SP 800-90A::Entropy Input vs SP 800-90B::Entropy Source Output
- MEGA::Forward Secrecy vs SP 800-90A::Prediction Resistance
- MEGA::Backward Secrecy vs SP 800-90A::Backtracking Resistance
- MEGA::Additional Input vs SP 800-90A::Additional Input

## Uncertain Mappings Requiring Review
- `SP 800-90A` -> `references` -> `SP 800-90A`: MEGA cites SP 800-90A; this node links the MEGA standard reference to the ingested SP 800-90A source document.
- `I_90A` -> `references` -> `SP 800-90A`: The MEGA I_90A input is explicitly the vendor questionnaire for SP 800-90A constructions.
- `CCN-DRNG` -> `related_to` -> `DRBG`: MEGA CCN-DRNG evaluates DRBG constructions and explicitly references SP 800-90A mechanisms.
- `CCN-EDRNG` -> `related_to` -> `DRBG`: MEGA CCN-EDRNG extends the DRNG context while still referencing SP 800-90A constructions.
- `Seed Material` -> `related_to` -> `Seed`: MEGA seed material and SP 800-90A seed construction cover the same seeding context without asserting full equivalence.
- `Seed Material` -> `related_to` -> `Seed Material`: Both documents discuss seed material explicitly as the basis for instantiation and reseeding.
- `Additional Input` -> `maps_to` -> `Additional Input`: MEGA additional input is explicitly aligned with the SP 800-90A additional input notion in the DRNG context.
- `Forward Secrecy` -> `related_to` -> `Prediction Resistance`: MEGA forward secrecy and SP 800-90A prediction resistance both concern limiting knowledge of future outputs, but the definitions are not stated as identical.
- `Backward Secrecy` -> `related_to` -> `Backtracking Resistance`: MEGA backward secrecy and SP 800-90A backtracking resistance both concern limiting knowledge of prior outputs, but the definitions are not stated as identical.
- `Post-Processing Component` -> `related_to` -> `DRBG Mechanism`: MEGA post-processing may be implemented by a DRBG mechanism, especially in HPTRNG and NPTRNG designs, without implying universal equivalence.
- `State Transition Function` -> `related_to` -> `Generate Function`: MEGA state transition function is exercised inside SP 800-90A generate and reseed processing, but the documents use different abstractions.
- `Output Function` -> `related_to` -> `Generate Function`: MEGA output function corresponds to the output-producing portion of the SP 800-90A generate function without being defined as the same entity.
- `CCN-DRNG-ALGORITHMIC` -> `maps_to` -> `SP 800-90A`: MEGA DRNG algorithmic evaluation explicitly includes an SP 800-90A compliance review for approved constructions.
- `CCN-EDRNG-ALGORITHMIC` -> `maps_to` -> `SP 800-90A`: MEGA EDRNG algorithmic evaluation explicitly includes an SP 800-90A compliance review for approved constructions.
- `Randomness Source` -> `maps_to` -> `Entropy source`: SP 800-90A randomness source is supplied by an entropy source or RBG and, in the approved entropy-source case, maps to the SP 800-90B entropy-source side of the architecture.
- `Entropy Input` -> `depends_on` -> `Entropy Source Output`: SP 800-90A entropy input is taken from the output of the randomness source; when that source is an SP 800-90B entropy source, this corresponds to the entropy-source output.
- `Fresh Entropy` -> `related_to` -> `Entropy Source Output`: SP 800-90A fresh entropy is provided by an entropy source or live entropy source, which is related to SP 800-90B entropy-source output.
- `Hash_df` -> `related_to` -> `Vetted Conditioning Component`: Hash_df is one of the conditioning constructions aligned with the vetted-conditioning discussion in SP 800-90B.
- `Block_Cipher_df` -> `related_to` -> `Vetted Conditioning Component`: Block_Cipher_df is one of the conditioning constructions aligned with the vetted-conditioning discussion in SP 800-90B.
- `Health Testing` -> `is_distinct_from` -> `Health Tests`: SP 800-90A health testing concerns DRBG assurance and self-tests, whereas SP 800-90B health tests concern entropy-source and noise-source behavior.
