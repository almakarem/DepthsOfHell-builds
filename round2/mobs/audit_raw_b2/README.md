# Batch 2 Tripo models (X1-X9): raw mesh coverage audit (before rigging)

Same tool and reading as `../audit_raw/README.md` (`tools/mob_tripo/raw_audit.py`, tripo-mobs). Red = backface (into a
one-sided shell), green = background. `montage3.jpg`: all nine, six views each. Sizes from batch-2026-12-15b MODEL-SPECS.

| Model | Tris | See-through (worst view) | Floating / split parts | Open shells & holes | Fix in mesh prep |
|---|---|---|---|---|---|
| X1 Maw | 15.7k | 9 % back: the throat's open bottom | stone ring and throat are separate shells 1 cm apart | throat open at the bottom (below the floor line) | sink the throat bottom under the floor or cap it; ring bound to root, throat/jaw/tongue to their bones |
| X2 Reliquary Mimic | 14.5k | 3 % front: a one-sided patch deep in the mouth | lid and box separate; 200 tiny studs/nails, 35 small plates 1-3 cm off | box and lid inner walls one-sided (16 % of the lower area) | close the throat; bind each stud/plate whole to lid or box; texture smear left as is (fine at the game camera) |
| X3 Watcher | 14.5k | 0 % | 25 cage/chain pieces 1-3 cm off the bars (links) | cage bars open as designed | bind each link to a chain bone (or AMSA's own 3D links); eye sphere is closed |
| X4 Glutton | 14.1k | 1.5 % low: inside the loincloth | loincloth is its own shell 1 cm off | loincloth one-sided | loincloth back; check the arms came out free of the belly (they did in the renders) |
| X5 Executor | 18.8k | 2 % low: inside of the leather apron | 11 small strap/rivet bits on the hood 1.2-1.6 cm off | apron one-sided | bind bits whole to the head; apron back |
| X6 Flagellant | 15.2k | 3 % low: inside the loincloth | none | loincloth one-sided | loincloth back (dark sackcloth hood is right) |
| X7 Hollow Cherub | 16.8k | 0 % | one watertight piece: wings are fused to the back | none | wings must be cut free at the root for flapping (weight the root as a soft blend) |
| X8 Mired Soul | 14.9k | 32 % from below only: the sludge base is open underneath (not seen from the game camera) | 14 mud drops floating 1-4 cm off (AMSA's known fix), sludge skirt shell 2 cm off | thin puddle ring (AMSA's known fix) | delete the drops; thicken/close the puddle ring; bind the skirt to the hem chains |
| X9 Possessed | 12.9k | 3 % front and sides: inside of the sleeves by the hands | one cloth shred 5.5 cm off at the hem (AMSA's known fix) | torn sleeves one-sided | delete or re-attach the shred; sleeve backs; thicken hem strands |
