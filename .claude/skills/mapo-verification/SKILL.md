---
name: mapo-verification
description: Vérification obligatoire avant toute production ou réponse sur les publications MÂPÔ (Reels, Stories, TikTok, carrousels, affiches). Empêche les doublons, les questions déjà posées et les contradictions avec les décisions validées. À utiliser avant chaque réponse qui touche à du contenu, à la programmation ou au stock.
---

# MÂPÔ — Vérification avant production

Cette skill s'applique avant toute réponse. Elle remplace le réflexe de poser à nouveau une question déjà tranchée.

## Étape 1 — Lire l'état réel

Lire, dans cet ordre :
1. `campagne/journal.md` : ce qui est fait, validé, programmé, publié, refusé.
2. `CLAUDE.md` : règles permanentes.
3. Metricool (`getScheduledPosts`, à partir d'aujourd'hui) : ce qui part réellement.
4. Windsor (`instagram`, 30 derniers jours) : ce qui est sorti et ses chiffres.

Ne rien affirmer sur l'état du compte sans avoir fait ces lectures dans la conversation en cours.

## Étape 2 — Contrôler les doublons

Avant de proposer un visuel :
- Chercher son nom de fichier et son identifiant dans `journal.md`, puis dans `reels/`, `stories/`, `photos/`, `tiktok/`.
- Un visuel déjà publié ou déjà programmé n'est pas proposé à nouveau. Un visuel déjà proposé mais jamais publié est signalé comme tel.

Avant de proposer un texte :
- Comparer avec les légendes des 20 dernières publications (Windsor `media_caption` ou Metricool `text`). Pas de légende répétée à l'identique, pas d'accroche déjà utilisée.

## Étape 3 — Contrôler la cohérence

- Le contenu respecte le principe validé : émotion d'abord, aucun prix, date ou lien en tête de légende, sauf validation écrite.
- Le contenu s'inscrit dans la série en cours (carnet de Noël, Reels « Pour quelqu'un »), ou dit explicitement pourquoi il en sort.
- Aucune Story à sondage ou à question, sauf demande écrite.

## Étape 4 — Produire

Donner le contenu avec son référencement : nom du fichier, date de publication prévue, identifiant Metricool si programmé.

## Étape 5 — Mettre à jour le journal

Avant de répondre, ajouter dans `campagne/journal.md` une ligne datée pour chaque action faite (création, validation, programmation, modification, refus). Pas de répétition : si une ligne existe déjà, la mettre à jour plutôt que d'en ajouter une autre.

## Interdits

- Poser une question dont la réponse est déjà dans `journal.md` ou dans `CLAUDE.md`.
- Dire qu'un contenu est « pas encore publié » sans l'avoir vérifié dans Windsor ou Metricool.
- Proposer une nouvelle version d'un contenu validé sans dire ce qui change.
- Annoncer une action (« je remplace », « je programme ») avant de l'avoir faite.
