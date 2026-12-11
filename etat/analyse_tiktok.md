# Analyse TikTok – vidéos SCP à succès (10/12/2026)

Échantillon : 50 vidéos. 33 sont des formats SCP variés et 17 sont au format **roulette** comme les nôtres (12 succès, 5 échecs sous 3 000 vues).
Le détail vidéo par vidéo (vues, likes, changements d'image, mouvement, notes) est dans `/tmp/claude-1000/s/214137595221/scratchpad/tiktok/notes.tsv`, un fichier temporaire.
Mesures :
- **chg10s** : nombre de changements d'image nets dans les 10 premières secondes ;
- **chg/min** : changements d'image par minute après 10 s ;
- **mouvement** : différence moyenne entre deux images, de 0 à 255.

## Le format roulette marche, et dans toutes les langues
| Compte | Vues | Abonnés | Ce qui se passe |
|---|---|---|---|
| horrorrobs (EN) | 2,7M / 645k | 82k | « Containment has failed. Let's see who escapes » |
| skelly_versefact (ID) | 1,3M | 47k | Copie du format horrorrobs, en indonésien |
| sana.animations (EN) | 923k / 537k | 151k | « Nightmare Roulette » |
| lightsoutroulette (EN) | 782k | 64k | |
| **noxy.cinema (FR)** | **699k** | 35k | « Roulette Horreur » |
| lastsafeoption (EN) | 322k | 8,6k | Roulette « versus » |
| historiaatrazos (ES) | 191k | 7,8k | « ¿Qué SCP te toca hoy? », exactement notre concept |

Plusieurs petits comptes (moins de 10k abonnés) dépassent 190k vues : le format porte les vues plus que l'audience du compte.

## Points communs des vidéos qui marchent
1. **Une phrase d'accroche parlée dès 0 s, en 2 temps.** Exemples : « Containment has failed. / Let's see who escapes », « Your nightmare just came true. / Let's see who it is tonight », « Lights out. One of them got out. Let's see who ».
2. **Une roulette très visuelle et courte.** On voit 8 à 12 monstres **dessinés**, chacun dans sa cellule sous un projecteur. Un titre fixe en haut (HORROR ROULETTE en blanc et rouge). Le résultat tombe **vers 4–5 s** : le monstre choisi s'allume et son nom s'affiche en grand.
3. **Ensuite, une histoire à la 2e personne : TU es dedans.** On ne fait pas une fiche descriptive. Exemples : « Ton premier mois comme gardien de nuit. Un centre commercial de 3 étages. À 0h14… », « Tu te réveilles dans une salle d'attente. Ticket n°7 », « Tu es D-Class, aujourd'hui tu nettoies sa cellule ».
   - Les phrases font 2 à 6 mots, avec des pauses.
   - Le texte est plein de détails concrets (« le café fume encore », l'heure exacte, un numéro).
   - On annonce **une règle unique** à respecter (« Une règle : ne jamais regarder son visage »).
4. **Une nouvelle image toutes les 2–3 s** qui illustre la phrase : objet en gros plan (ticket, radio, porte), lieu, monstre. Les gagnants tournent autour de 23–37 changements par minute, avec un mouvement de 21 à 37.
5. **Sous-titres en majuscules, 1 à 3 mots à la fois, avec 1 mot-clé en couleur** (rouge, parfois jaune ou bleu) au centre bas.
6. **La fin pose une question au spectateur** (« Tu survis ? », « Où tu aurais couru ? », « Quel SCP ensuite ? ») pour faire réagir en commentaire. On peut aussi faire une série en parties (Part 1/2).
7. **On choisit des SCP stars** : 096, 173, 682, 049, 035, 999. Les SCP obscurs font 5 à 20 fois moins de vues.
8. **Deux styles graphiques dominent** :
   - de la 3D simple « Roblox / low-poly » ;
   - du cartoon 2D épuré (lignes nettes, aplats, éclairage dramatique).

   Le **pixel art** (classe.keter, 113k en FR) et le dessin simple (agianghdmedia, 945k) marchent aussi. La qualité de rendu compte moins que la **lisibilité** et le **changement d'image**.

## Ce que font les échecs (roulette, sous 3 000 vues)
- **Récit à la 3e personne** (« Dex croise 096 ») au lieu de « tu ». Le résultat tombe tard (7 s).
- **Roulette en liste de noms** (texte) au lieu de monstres dessinés, puis des plans sombres presque fixes (7 changements/min).
- **Réupload ou copie identique** d'une vidéo existante : TikTok ne la diffuse pas.
- **SCP obscur, vidéo longue** (près de 2 min).
- Une bonne qualité 3D sur un compte à 3 abonnés fait quand même 295 vues : la DA ne suffit pas. La régularité et l'ancienneté du compte comptent aussi.

## Autres enseignements (hors roulette)
- Un même script copié mot pour mot fait 1M sur deux comptes différents (« You are SCP-682 »). **C'est le script qui fait la vidéo.**
- Ce qui accroche :
  - un paradoxe en une phrase (« Si tu le frappes… c'est toi qui as mal », 14 % de likes) ;
  - un interdit (« Ne parle jamais de lui ») ;
  - de l'humour familier (« il pourrait dunker sur LeBron ») ;
  - un « versus » ;
  - une histoire d'origine racontée comme un conte.
- Une face cam ou un « prof » qui récite une fiche ne prend pas, même sur un gros compte (site_42 : 3,1M d'abonnés, 26k vues).

## À comparer avec nos vidéos
Je n'ai pas encore mesuré nos MP4 : ffmpeg n'est pas installé sur le PC local, la mesure se fera dans le cloud. Les points à vérifier :
- À quelle seconde tombe le résultat ? La roulette dure aujourd'hui 1,5 à 7 s ; les gagnants révèlent vers 4–5 s.
- Combien de changements d'image par minute après la roulette ? La cible est de 20 à 35.
- Le récit est-il à la 2e personne avec une règle unique ?
- Y a-t-il une question finale ?
