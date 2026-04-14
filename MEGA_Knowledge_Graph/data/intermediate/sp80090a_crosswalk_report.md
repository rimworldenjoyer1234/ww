# SP 800-90A Crosswalk Report

- SP 800-90A ↔ SP 800-90B edges: `7`
- MEGA ↔ SP 800-90A edges: `16`
- Crosswalk note validation failures: `0`

## SP 800-90A ↔ SP 800-90B
- `SP 800-90A` -> `related_to` -> `SP 800-90B Source Document`
- `Randomness Source` -> `maps_to` -> `Entropy source`
- `Entropy Input` -> `depends_on` -> `Entropy Source Output`
- `Fresh Entropy` -> `related_to` -> `Entropy Source Output`
- `Hash_df` -> `related_to` -> `Vetted Conditioning Component`
- `Block_Cipher_df` -> `related_to` -> `Vetted Conditioning Component`
- `Health Testing` -> `is_distinct_from` -> `Health Tests`

## MEGA ↔ SP 800-90A
- `SP 800-90A` -> `related_to` -> `SP 800-90C`
- `SP 800-90A` -> `references` -> `SP 800-90A`
- `SP 800-90A` -> `references` -> `SP 800-90A`
- `I_90A` -> `references` -> `SP 800-90A`
- `CCN-DRNG` -> `related_to` -> `DRBG`
- `CCN-EDRNG` -> `related_to` -> `DRBG`
- `Seed Material` -> `related_to` -> `Seed`
- `Seed Material` -> `related_to` -> `Seed Material`
- `Additional Input` -> `maps_to` -> `Additional Input`
- `Forward Secrecy` -> `related_to` -> `Prediction Resistance`
- `Backward Secrecy` -> `related_to` -> `Backtracking Resistance`
- `Post-Processing Component` -> `related_to` -> `DRBG Mechanism`
- `State Transition Function` -> `related_to` -> `Generate Function`
- `Output Function` -> `related_to` -> `Generate Function`
- `CCN-DRNG-ALGORITHMIC` -> `maps_to` -> `SP 800-90A`
- `CCN-EDRNG-ALGORITHMIC` -> `maps_to` -> `SP 800-90A`

## Validation Issues
- None.
