# Medication panel — priced in the prototype (σ, k) frame + CASCADE, 24 Dec 2026

**Frame.** Prototype Layer 2/3 (gamma-CTH extraction + Fick), calibrated to Patient 1:
σ/MTT 1.155, k_patient 1.375 (E = 0.542), k_healthy 2.199 (E = 0.85 at σ 0.39),
content 197.8 mL/L, CO 29.38 L/min, baseline peak VO₂ 3,150 mL/min, flow cost 18.65 L/min at VO₂ 2,000.
"d-gap closed by X%" moves k X% of the way from k_patient toward k_healthy.
Drug→parameter mappings are the Dec 1, 2026 league table's stated modelling judgements, not measurements.
**Known frame caveat (Dec 1 dossier, Limit 7): this CTH frame prices σ-correction ~3× higher than Twin v3 did.**
Twin v3 numbers are shown alongside where they exist; the truth likely sits between the two frames,
and a NIRS trace is what would collapse the disagreement.

## Ranked panel (prototype frame)

| # | Scenario (mapping) | E | Peak VO₂ | ΔVO₂ | Flow cost Δ | Anchor quality |
|---|---|---|---|---|---|---|
| 1 | Sulodexide large (σ×0.50, d 50%) | 0.754 | 4,381 | +39.1% | −28.1% | judgement grid, upper end |
| 2 | Sulodexide moderate (σ×0.75, d 25%) | 0.647 | 3,763 | +19.4% (Twin: +9.7%) | −16.3% | Dec 1 primary scenario |
| 3 | Statin (σ×0.78, d 30%) | 0.645 | 3,747 | +19.0% (Twin: +11.1%) | −15.9% | **ANCHORED — Meuwese 2009: glycocalyx volume ~33% of deficit recovered in 8 wk** |
| 4 | BPC-157 even growth +30% (network run) | 0.623 | 3,621 | +15.0% | −13.0% | pattern scenario only, no drug data |
| 5 | Pentoxifylline (σ×0.78, d 12%) | 0.621 | 3,607 | +14.5% (Twin: +6.2%) | −12.7% | PAD tissue-O₂ signal only |
| 6 | Aspirin+heparin strong (σ×0.80) | 0.597 | 3,471 | +10.2% | −9.3% | UNANCHORED — patency→σ judgement, new here |
| 7 | Endocalyx Pro = ½ sulodexide-moderate | 0.595 | 3,455 | +9.7% | −8.8% | UNANCHORED — no human recovery data |
| 8 | Sulodexide small (σ×0.90, d 10%) | 0.583 | 3,390 | +7.6% | −7.1% | judgement grid |
| 8= | Endocalyx Pro = sulodexide-small | 0.583 | 3,390 | +7.6% | −7.1% | UNANCHORED — ceiling is the sulodexide rows |
| 10 | Midodrine (σ×0.88, σ leg only) | 0.575 | 3,342 | +6.1% (Twin: +8.7%) | −5.7% | preload leg not in this frame — understated |
| 11 | Aspirin+heparin modest (σ×0.90) | 0.569 | 3,309 | +5.1% | −4.8% | UNANCHORED |
| 12 | Tadalafil benefit sign (d 15%) | 0.561 | 3,261 | +3.5% (Twin: +3.5%) | −3.4% | no anchor in phenotype |
| 13 | BPC-157 null (quiescent tissue) | 0.542 | 3,150 | 0.0% | 0.0% | Brcic 2009 context-dependence |
| 14 | Tadalafil harm sign (σ×1.15) | 0.502 | 2,920 | −7.3% (Twin: −7.8%) | +7.9% | malignant-CTH sensitivity |
| 15 | BPC-157 uneven growth +30% (network run) | 0.442 | 2,566 | −18.5% | +22.8% | pattern scenario only |

## CASCADE cross-check (even comb network, tissue O₂ at 10,000 points)

| Scenario | Mean tissue O₂ | Tissue >1% O₂ | Far-half mean |
|---|---|---|---|
| Even baseline | 0.0599 | 56.1% | 0.0727 |
| Diffusivity +25% (diffusion-leg proxy: sulodexide/statin class) | 0.0673 (+12.4%) | 66.2% | 0.0814 |
| Terminal radii +15% (vasodilation proxy: NO leg) | 0.0624 (+4.2%) | 57.9% | 0.0758 |

Directionally consistent with the prototype frame: the diffusion/glycocalyx leg buys
more tissue oxygenation than pure vasodilation, and both are dwarfed by the pattern
effect (clustered growth drove far-half O₂ to 0.002 in the earlier CASCADE run).

## Reading of the panel
- The glycocalyx pair (sulodexide, statin) top the ranking in both frames; the statin
  row is the only one anchored to a human measurement of the actual mechanism.
- Endocalyx Pro can only be priced as a fraction of sulodexide; its rows are ceilings,
  not estimates. The probe's shedding panel + sensor are what would anchor it.
- Aspirin/heparin price respectably *if* the patency→σ judgement holds — it is the
  panel's most testable unanchored claim (a NIRS trace on/off would see σ move or not).
- Everything σ-heavy (pentoxifylline above all) is worth ~2–3× less under Twin v3 than
  under this frame. Do not rank σ-drugs across frames.
- BPC-157's spread (+15% / 0% / −18.5% by pattern) remains wider than most drugs'
  entire effect — pattern risk dominates drug choice in the angiogenic class.

Files: panel.py / panel_results.json (prototype), external/cascade/exp/{even_diff,even_vaso}.json (CASCADE).
