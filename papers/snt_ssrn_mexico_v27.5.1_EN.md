# Shadow Node Theory – Mexico Public Finance Update v2.7.5.1

## Abstract
This note updates SNT v2.7.5.1 with the INEGI EFIPEM 1989-2025 state public finance corpus. First layer fits R(t)=National/State follow R(t)=a·t^b. Mean b = -0.049, median -0.074, 43/62 convergence cases, 19/62 mild satellization, zero superlinear b≥1. No ACO-qualifying collapses are identified at the aggregate National/State level. Results are consistent with the descriptive SNT framework and the 5-Event Wall findings in digital/genomic domains.

## 1. Data
EFIPEM estatal anual 1989-2025, Ingresos y Egresos totales por entidad. Ratio R(t)=National/State.

## 2. First layer results
62 fits. Mean b -0.049, std 0.146. No b≥1. Distribution consistent with convergence.

## 3. ACO-A
No functional extinction + identifiable absorption observed at aggregate level. ACO layer remains empty for EFIPEM.

## 4. Conclusion
Mexico fiscal data reinforces the descriptive SNT narrative of weak satellization and relative convergence. Premises of superlinearity are not supported.

## References
SNT v2.7.5.1, papers/marco_teorico.md v34, reconstruction_real/claims.yaml.

---

## Reproduction note (2026-12-14, appended without rewriting the text above)

The figures in this note (62 fits, mean b = −0.049, median −0.074, 43/62 and 19/62, none with b ≥ 1, std 0.146) reproduce exactly from the versioned INEGI raw data with the reconstructed script `reconstruction_real/code/efipem_ajuste.py` ([`reconstruction_real/data/efipem/LEEME.md`](../reconstruction_real/data/efipem/LEEME.md)). The reproduction found three caveats the text does not state:

1. **Double counting:** the recipe sums every INEGI breakdown level (Tema, Capítulo, Concepto, Partida), so each peso is counted several times.
2. **Not 62 independent cases:** at the «Tema» level, total revenue equals total expenditure in all 1,147 state-years, so Ingresos and Egresos give the same series for each state. The current headline is **31 states (Mexico City excluded): 23 mild convergence / 8 mild satellization / 0 superlinear**. Under the corpus autocorrelation control, 20 to 26 of 31 are significant (AR(1) bound) and 24 of 31 with Newey-West.
3. **Share note:** R = total / state includes the state itself in the total (R = 1 / the state's share) and excludes Mexico City.

The 62-fit figures stand as a reproduction of what was published. See `README.md` and `CHANGELOG.md` (2.8.0).
