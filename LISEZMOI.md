# RYMEMBER — page de vote (dépôt rymember-votes)

Tout Claude publie lui-même ses lots ici, sans orchestrateur. La page se met à jour en ~1 minute.

- Mettre un lot en ligne : depuis rymember-engine, `python3 votes/pousser.py <id>` (copie `votes/lots/<id>/` ici et pousse).
  À la main : copier le dossier dans `lots/<id>/` (lot.json + mp4 + propositions.md facultatif), commit, push.
- Les votes d'Arthur arrivent dans `votes/<lot>__<num>__<horodatage>.json` (le plus récent fait foi) : `git pull` pour les lire.
- `index.json` est reconstruit tout seul par GitHub Actions (`construire_index.py`) : ne jamais l'écrire à la main.
