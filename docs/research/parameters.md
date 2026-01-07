# Parameter Ranges and Sources (Initial)

Note: Values are placeholders to be refined. Ranges represent typical conditions for Apis mellifera; extremes and context dependence are noted.

Flight and navigation

- Flight speed (level, no load): ~4–7 m/s. Load reduces speed. [Srinivasan 2011; review]
- Foraging range: typically up to 2–3 km, occasionally >5 km. [Seeley 1995; field studies]
- Optic flow-based odometry; distance encoding nonlinearity at long distances. [Srinivasan 2011]

Dance communication

- Waggle angle noise (SD): ~10–15°. Increases with distance and wind. [von Frisch 1967; later quantifications]
- Dance duration scales with distance; saturation beyond several km. [Seeley 1995]
- Recruitment probability depends on dance intensity and follower thresholds. [Beekman & Lew 2008]

Physiology and tasks

- Basal metabolic rate at rest on comb: order 10^-3 energy units/s (model scale). To be mapped to joules. [Camazine 2001]
- Age polyethism: nursing ~0–10 d; middle-age tasks ~10–20 d; foraging >20 d (colony dependent). [Seeley 1995]

Colony and thermoregulation

- Brood nest target temp: ~35 °C. [Tautz 2008]
- Fanning thresholds: around 36–38 °C (individual variability). [empirical reports]
- Nectar intake rates depend on bloom availability; colony-level satiation effects. [Fewell & Winston 1992]

Environment

- Ambient temp typical range for activity: ~10–35 °C; flight impaired below ~10–12 °C and at heavy rain. [field observations]
- Wind affects flight speed and recruitment success. [various]

Each parameter in `data/parameters/*.yaml` will carry a `source` tag or be linked by hash to this document with citation keys.
