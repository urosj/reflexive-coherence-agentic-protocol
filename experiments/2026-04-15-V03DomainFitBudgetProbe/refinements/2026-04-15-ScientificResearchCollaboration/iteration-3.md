# Iteration 3

Repaired split-mode artifact semantics after exposing that the proposal node had no explicit weight field. The proposal is now recorded with weight 0.0, and the CLI now treats missing artifact weight in split mode as a structural error instead of silently defaulting it to zero on read.
