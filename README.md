# Révisions GEA (BUT GEA GC2F, 2e année)

Site : https://cnononoe.github.io/revisions/

## Ajouter un cours

1. Ouvre le dossier de la matière dans `depot/` (ex. `depot/fisca-s3`), puis **Add file → Upload files**.
2. Ajoute les photos du cours (une page par photo, sans papiers personnels visibles : le dépôt est public).
3. Dans le message du commit, écris le titre du cours, avec une consigne si besoin (« photos seules », remarque de la prof…).
4. **Commit changes** : l'agent École se déclenche tout seul (onglet Actions) et publie le cours sur le site en 5 à 10 minutes.

Sans photo : crée `depot/<matiere>/consignes.txt` avec le titre et le mot « référence », et l'agent rédige le cours d'après le programme national.

## L'agent École

- Se déclenche à chaque dépôt de photos, vérifie toutes les heures s'il reste des photos en attente, et ajoute chaque nuit de nouveaux quiz et sujets de rédaction.
- Ses instructions sont dans `CLAUDE.md` ; le déclencheur dans `.github/workflows/ecole.yml`.
- Il utilise l'abonnement Claude de Noé via le secret `CLAUDE_CODE_OAUTH_TOKEN`.

## Organisation

- `index.html` : le site (fiche, cours, quiz, rédaction, cartes, suivi).
- `cours/` : un fichier par cours ; `cours/sources/` : transcriptions des photos.
- `data/` : matières, catalogue des cours, journal de l'agent.
- `depot/` : photos à traiter ; `depot/_traites/` : photos déjà traitées.
