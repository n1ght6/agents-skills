# Advanced Testing

Metamorphic: known relation between transformed inputs/outputs (OBB rotate/inverse plus independent corner oracle). Differential: compare same inputs to independent implementation, resolve disagreements. Stateful: generate legal sequences and check invariants. Fuzz only isolated bounded inputs. Contract tests check consumer/provider schema. Visual snapshot must be reviewed before updating; never approve blindly. Use only relevant method.
