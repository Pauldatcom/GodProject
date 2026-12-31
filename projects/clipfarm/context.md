# Clip Farm — contexte projet

Repo cible : `repos/perso/clipfarm` (créé par la story #33). Epic : Pauldatcom/GodProject#32, story de lancement : #33.

## Décisions du kick-off (31/12/2026)

- **Initiative** : projet « clip farm » — test 6 mois coût vs revenu. Le repost pur est écarté (démonétisation quasi certaine sur les 3 plateformes) ; on produit du **contenu transformé**.
- **Epic #32 = hypothèse unique** : une chaîne scrape → transform → post produit 15 clips/sem (≤ 5 h/sem humain, ≤ 80 €/mois outillage). Le ROI 6 mois sera un epic ultérieur.
- **Niche** : gadgets/tech & cuisine. **Langue** : FR. **Plateformes v1** : TikTok + mirror YouTube Shorts (Instagram hors v1).
- **Monétisation visée** : affiliation TikTok Shop d'abord (story 3), YPP ensuite en bonus.
- **Budget outillage** : plafond 80 €/mois — dépassement = décision Act.
- **Post v1** : semi-manuel planifié ; pas d'API de post non-officielle (risque de ban).
- **Comptes de test uniquement**, jamais un compte personnel.

## Choix techniques MVP (story #33)

- Stack : Python + uv · ruff · pyright · pytest, tout via `uv run`.
- Source de scrape MVP : contenus **YouTube Creative Commons** (yt-dlp, filtre licence CC) — ToS-compatible et documentable ; scraping TikTok direct écarté du MVP (fragilité anti-bot).
- Transformation : ffmpeg (recut 9:16) · sous-titres `faster-whisper` local · TTS `edge-tts` (voix FR, gratuit). Coût MVP cible : 0 €.
- Sortie : clips MP4 finis dans un outbox + file de post (le posting réel reste manuel en MVP — l'automatisation de post n'existe pas légitimement pour un usage perso).

## Risques connus

- Détection « unoriginal » floue : deux transformations identiques, un flag, l'autre non — la donnée de flag rate est un livrable de l'epic, pas un bug.
- Modèles locaux (faster-whisper) : ~1 Go de téléchargement au premier run, CPU suffisant pour des shorts.
