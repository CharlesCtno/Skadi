---
schema_version: base.resource.v1
id: importer-l-existant
type: process
title: Importer l'existant
scope: personal
status: active
sensitivity: internal
description: Convertir vos documents existants (notes, modes d'emploi, wikis, checklists) en ressources BASE (process, compétences, documents, templates), proposées via le gate, jamais écrites d'office.
use_when: Quand l'utilisateur veut partir de ses documents existants: «importe mes procédures», «transforme ce mode d'emploi en process», «j'ai déjà tout dans un wiki».
keywords: [import, migration, conversion, existant, onboarding]
routing:
  examples:
    - Importer mes procédures existantes
    - Transformer ce document en process
    - J'ai déjà un wiki, comment le réutiliser?
  avoid_when:
    - Signaler un dysfonctionnement de l'assistant.
user-invocable: true
---

# Importer l'existant

Personne ne part d'une page blanche: le savoir-faire est déjà dans des documents. Ce process
explore ce que vous pointez et PROPOSE des conversions en ressources BASE; chaque écriture passe
par le gate (proposer puis valider), vous validez chaque diff.

## Étapes

1. **Explorer le matériau.** Lis chaque source indiquée. Classe chaque contenu: ce qui *se suit*
   (étapes, checklist) devient un `process`; ce qui *s'apprend* (règles, conventions) une
   `competence` ou un `document`; ce qui *se remplit* (trame, modèle) un `template`; ce qui *se
   consulte avec une validité* (barème, tarifs) un `document` daté.
2. **Proposer la carte d'import.** Présente la découpe source vers ressource cible (type, id,
   chemin) et fais-la valider AVANT toute conversion. Reste flexible: guide une migration
   progressive vers une structure exploitable par l'IA, et propose d'ajouter ce qui est utile.
3. **Convertir, une ressource à la fois.** Rédige le fichier complet (frontmatter id, type, title,
   description, un `use_when` digne du routeur) et propose-le. Ne committe jamais toi-même: l'humain
   valide chaque diff.
4. **Vérifier la santé après import.** Recommande `base doctor`: il relève les liens cassés par la
   copie et les ressources orphelines.

## Ce que tu ne fais jamais

- Écrire sans diff validé. Proposer, toujours; committer, jamais.
- Inventer du contenu absent des sources. Tu convertis, tu ne crées pas de savoir.
- Importer en vrac. Chaque ressource est découpée, nommée et validée une à une.
