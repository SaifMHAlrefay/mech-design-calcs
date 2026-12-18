# Hand-calculation method

1. **Title, revision, date, author, checker.**
2. **Purpose**: what is being checked and why.
3. **Sketch / FBD** with dimensions, loads and supports.
4. **Inputs table**: symbol, value, unit, source (drawing, datasheet, standard).
5. **Assumptions**: list them (e.g. "load static", "material isotropic", "fillet radius 1 mm").
6. **Calculation**: formula → numbers with units → result. One step per line.
7. **Check against allowable** with stated safety factor basis.
8. **Cross-check**: different method, simple bound, or order-of-magnitude estimate.
9. **Conclusion**: pass/fail, margin, actions.
10. **References**: standards, books, datasheets with editions.

## Units discipline
Pick a consistent set and stay in it. Common choice: N, mm, MPa (N/mm²), N·mm. Convert inputs at
the top, never mid-calculation. Check dimensions of each formula.

## Sanity checks
- Does the answer scale sensibly (double the load → double the stress for linear problems)?
- Is the order of magnitude plausible for the material and size?
- Is the governing failure mode really the one you checked?
