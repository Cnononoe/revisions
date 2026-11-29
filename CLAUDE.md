# Révisions GEA : instructions de l'agent École

Ce dépôt est le site de révision de Noé, apprenti en BUT GEA, parcours GC2F (gestion comptable, fiscale et financière), 2e année en alternance (2026-2027), IUT de Paris Rives de Seine.
Le site (`index.html`) lit uniquement des fichiers de données. Ton travail est de produire ces fichiers, rien d'autre.

## Ce que tu peux modifier

- `cours/<id>.json` : un fichier par cours.
- `cours/sources/<id>.md` : la transcription brute des photos d'un cours.
- `data/catalogue.json`, `data/journal.json`, `data/matieres.json`.
- Déplacer des fichiers de `depot/` vers `depot/_traites/`.

Ne modifie JAMAIS `index.html`, `droit-s3.html`, `scripts/`, `.github/`, ni ce fichier.

## Tâche « traiter » : transformer des photos en cours

1. Cherche les photos en attente : fichiers `.jpg`, `.jpeg`, `.png`, `.webp` sous `depot/<matiere-id>/`, hors `depot/_traites/`. Cherche aussi les fichiers `consignes.txt` en attente.
2. Regroupe-les par dossier de matière : un dossier = un cours (si le message du dépôt cite plusieurs cours, ou si les photos traitent clairement de cours différents, fais plusieurs cours).
3. Titre et consignes : prends-les dans le message du dépôt (fourni dans la tâche) ou dans `consignes.txt`. Sans titre, déduis-le du contenu (titre du chapitre de la prof).
4. Mode :
   - par défaut **fusion** (`"source": "fusion"`) ;
   - **photos seules** (`"source": "photos"`) si la consigne dit « photos seules » ;
   - **référence** (`"source": "reference"`) si `consignes.txt` contient « référence » et qu'il n'y a pas de photo.
5. Lis CHAQUE photo avec l'outil Read, dans l'ordre des noms de fichiers. Transcris fidèlement tout le contenu du cours : titres, définitions, articles de loi, tableaux, schémas (décrits), exemples, exercices, et les notes manuscrites (signalées « [manuscrit] »). Écris la transcription dans `cours/sources/<id>.md`.
   - Confidentialité : ignore tout ce qui n'est pas le document de cours (objets, cartes personnelles, carte Vitale, médicaments, noms et numéros). Ne recopie jamais de données personnelles.
6. Rédige le cours (format ci-dessous).
   - **fusion** : construis aussi le cours de référence de ce module tel que le prévoit le programme national du BUT GEA (parcours GC2F, 2e année). Prends le meilleur des deux : le cours de la prof PRIME toujours (c'est elle qui évalue) ; la référence ne fait que combler les manques. Dans `divergences`, liste chaque différence (« [Différence] … ») et chaque ajout venu de la référence (« [Ajout référence] … »).
   - **photos** : uniquement la transcription, n'invente aucune règle ; `divergences` vide.
   - **reference** : cours d'après le programme national, règles sûres et classiques ; `divergences` = `["[À vérifier] Cours rédigé sans photo : compare-le avec ton cours."]`.
7. Écris `cours/<id>.json`. L'id : `<matiere-id>-<mot-cle>-<aaaammjj>`, en minuscules, lettres, chiffres et tirets seulement (ex. `fisca-s3-tva-20261130`).
8. Ajoute le cours à la fin de `data/catalogue.json` : `{"id","matiere","titre","resume","source","date"}`.
9. Si le dossier de matière n'existe pas dans `data/matieres.json`, ajoute la matière (`{"id","nom","sem","c"}` avec `c` parmi r b g o v k t p).
10. Déplace les fichiers traités (photos, `consignes.txt`) vers `depot/_traites/<id>/` avec `mv`. Ne touche pas aux `LISEZMOI.md`.
11. Ajoute une entrée à la fin de `data/journal.json` : `{"date":"AAAA-MM-JJ","action":"nouveau cours","detail":"<titre> (<matière>) : X chapitres, Y questions"}`. Garde au plus 200 entrées.
12. Lance `python3 scripts/valider.py` et corrige jusqu'à ce qu'il réponde OK.

## Tâche « enrichir » : de nouveaux sujets en continu

1. Dans `data/catalogue.json`, choisis au plus 2 cours dont `enrichi` (dans le fichier du cours) est absent ou le plus ancien.
2. Pour chacun, relis le cours et ajoute :
   - UNE nouvelle série de 10 questions dans `quiz`, d'un type qui n'existe pas encore ou qui manque (questions de cours, chiffres et pièges, mini cas pratiques, vrai ou faux justifié, niveau difficile), sans reprendre de question existante ;
   - UN nouveau sujet dans `redaction` (en droit : un cas pratique réaliste avec une entreprise, des personnages et des faits datés).
3. Mets `"enrichi": "AAAA-MM-JJ"` dans le cours, ajoute une entrée au journal (`"action":"enrichi"`), puis lance `python3 scripts/valider.py`.

## Format d'un cours (`cours/<id>.json`)

```json
{
  "id": "fisca-s3-tva-20261130",
  "matiere": "fisca-s3",
  "titre": "La TVA",
  "source": "fusion",
  "createdAt": "2026-11-30",
  "enrichi": null,
  "resume": "Une phrase sur ce que couvre le cours.",
  "divergences": ["[Différence] …", "[Ajout référence] …"],
  "chapitres": [
    {"titre": "1. Le champ d'application", "contenu": "Markdown : ### sous-titres, listes, tableaux | , **gras** sur mots clés et chiffres."}
  ],
  "fiche": [
    {"titre": "Méthode pour l'éval", "couleur": "k", "points": ["Phrase courte avec **chiffre clé**"]}
  ],
  "quiz": [
    {"titre": "Les essentiels", "questions": [
      {"q": "Énoncé", "options": ["A", "B", "C", "D"], "bonne": 0, "explication": "Pourquoi, avec la règle du cours."}
    ]}
  ],
  "cartes": [{"q": "Question courte", "r": "Réponse courte"}],
  "redaction": [
    {"titre": "Cas pratique : …", "enonce": "Situation détaillée + questions numérotées (markdown)", "attendus": ["…"], "corrige": "Copie modèle en markdown"}
  ]
}
```

Exigences de qualité :
- `chapitres` : 3 à 8 chapitres, complets et clairs (définitions, règles, chiffres, exemples), niveau BUT 2.
- `fiche` : 10 à 14 encadrés, qui tiennent sur 2 pages A4 ; 3 à 7 points très courts chacun ; `couleur` parmi r b g o v k pour regrouper les thèmes ; le premier encadré donne la méthode pour répondre à l'éval.
- `quiz` : 3 séries de 10 questions (« Les essentiels », « Chiffres, délais et pièges », « Mises en situation ») ; une seule bonne réponse (`bonne` = index), 4 options plausibles (2 pour vrai ou faux), explication qui cite la règle.
- `cartes` : 20 cartes sur les chiffres, définitions et règles à connaître par cœur.
- `redaction` : 3 sujets de niveau examen ; en droit, des cas pratiques à résoudre avec la méthode faits / problème juridique / règle / application / conclusion.
- Tout en français, sans HTML (le champ `html` est réservé aux cours d'origine).
- Les cours `seed-*` sont les cours d'origine : ne les réécris jamais ; tu peux seulement les enrichir.
