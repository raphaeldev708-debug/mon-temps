# PRD : mon-temps (version 1)

## 1. Le problème

Beaucoup d'adultes ont l'impression de perdre leur temps (téléphone, scroll, journées qui passent sans envie) sans comprendre **pourquoi**, ni ce qui leur fait **vraiment** du bien.

Les apps actuelles :
- **bloquent** les apps (Opal, temps d'écran) mais n'aident pas à comprendre ;
- **gamifient** (points, séries, quêtes) et poussent à rester encore plus sur le téléphone ;
- demandent d'**écrire des paragraphes** (journaux), donc on abandonne en une semaine.

## 2. La solution

Une app qui aide à **comprendre où passe son temps et ce qui donne envie de se lever le matin**, en 30 secondes par jour, puis qui laisse tranquille.

Principes :
1. **Rapide** : le bilan du soir prend 30 secondes maximum.
2. **Discrète** : pas de points, pas de séries, au plus un rappel par jour.
3. **Révélatrice** : l'app montre des liens que la personne ne voyait pas (« tes meilleurs jours, tu as fait du sport »).
4. **Respectueuse** : les données sont privées et peuvent être supprimées.

## 3. Pour qui

- **Utilisateur principal** : un adulte (18-35 ans) qui sent qu'il subit ses journées et veut reprendre le contrôle, sans app culpabilisante.
- **Premier utilisateur** : Guerin lui-même, pendant 3 semaines.

## 4. Parcours utilisateur (V1)

1. Je crée un compte (email + mot de passe).
2. Chaque soir, j'ouvre l'app et je remplis mon bilan :
   - une ligne pour résumer ma journée ;
   - ma note de 1 à 5 ;
   - les activités de la journée, chacune marquée **choisie** ou **subie** ;
   - mon temps d'écran (en minutes, recopié depuis le téléphone).
3. Je vois mon historique sous forme de calendrier, et je peux corriger un bilan.
4. Je vois un graphique de ma note sur la semaine et le mois.
5. Après 7 bilans ou plus, l'app me montre ses premières découvertes.

## 5. Fonctionnalités de la V1

| # | Fonctionnalité | Priorité |
|---|---|---|
| 1 | Création de compte et connexion | Indispensable |
| 2 | Bilan du soir (1 par jour) | Indispensable |
| 3 | Une ligne pour résumer la journée | Indispensable |
| 4 | Note de la journée de 1 à 5 | Indispensable |
| 5 | Activités à cocher, choisies ou subies | Indispensable |
| 6 | Saisie du temps d'écran | Indispensable |
| 7 | Historique en calendrier | Indispensable |
| 8 | Modifier un bilan passé | Indispensable |
| 9 | Graphique de l'humeur (semaine / mois) | Important |
| 10 | Premières découvertes simples | Important |

**Hors V1** (versions suivantes) : bilan hebdo, expérience de la semaine, intention du matin, carnet de curiosité, app mobile, import automatique du temps d'écran, abonnement.

## 6. Les découvertes (règles de la V1)

Calculées côté serveur, seulement à partir de 7 bilans :
- **Activité qui fait du bien** : pour chaque activité, la note moyenne des jours **avec** contre les jours **sans**. On affiche les écarts de plus de 0,5 point, si l'activité apparaît au moins 3 fois.
- **Effet de l'écran** : la note moyenne des jours à plus de 3 h d'écran contre les autres.
- **Choisi ou subi** : la note moyenne selon la part d'activités choisies dans la journée.

Chaque découverte est formulée en une phrase simple, avec le nombre de jours sur lequel elle repose.

## 7. Données (première version du modèle)

- **users** : id, email, password_hash, created_at
- **activities** : id, user_id, name (ex. « sport », « scroll », « potes »). Une liste par défaut est créée à l'inscription.
- **day_entries** : id, user_id, date (unique par utilisateur), summary, mood (1-5), screen_time_minutes, created_at, updated_at
- **entry_activities** : entry_id, activity_id, kind (`chosen` ou `endured`)

## 8. Technique

- **Front** : React (Vite)
- **Back** : Python, FastAPI, SQLAlchemy
- **Base de données** : PostgreSQL (SQLite accepté en local pour démarrer)
- **Auth** : mot de passe haché (bcrypt), jeton JWT
- **Mise en ligne** : à décider à la fin de la V1

## 9. Comment on sait que la V1 réussit

- Guerin remplit son bilan au moins 5 soirs sur 7 pendant 3 semaines.
- Au moins une découverte le surprend ou change quelque chose dans ses journées.
- Le bilan prend vraiment moins de 30 secondes.

## 10. Questions ouvertes

- Nom définitif de l'app.
- Liste d'activités par défaut.
- Heure du rappel du soir (V2).
