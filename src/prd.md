# APP consulting

PRODUCT REQUIREMENT DOCUMENT (PRD)
Version complète – Vision fondatrice

## 0. Métadonnées
- Nom de travail : Recruiting & Business Intelligence Platform for Consulting Firms
- Type de produit : B2B SaaS – Consultance / Staffing / Business Management
- Objectif du document : Définir le comportement fonctionnel, organisationnel et décisionnel du produit dans sa version cible.

## 1. Résumé exécutif
La plateforme est un système de pilotage, d’exécution et d’intelligence du recrutement orienté business, destiné aux boîtes de consultance.
Elle permet de gérer l’intégralité du cycle business d’un besoin — de sa réception jusqu’au démarrage du consultant chez le client — sans outils externes, en garantissant :
- exécution réelle des actions dans l’app (emails, envois de CV, assignations)
- traçabilité complète
- reporting automatique
- capitalisation de la mémoire candidats
- continuité de la relation client
- recommandations intelligentes basées sur l’historique réel
La plateforme ne remplace pas les humains.
Elle augmente la qualité et la vitesse des décisions humaines.

## 2. Problème & opportunité
### 2.1 Constat terrain (consultance)
- Le recrutement est tiré par le business client
- Les Business Managers :
  - créent les besoins
  - pilotent la relation client
  - envoient les candidats
  - rendent compte à la direction
- Les outils actuels sont fragmentés :
  - LinkedIn / job boards
  - ATS
  - CRM
  - Excel
  - emails
Résultat :
- tâches répétitives
- reporting manuel
- perte d’information
- faible réutilisation des candidats
- dépendance aux individus

### 2.2 Problèmes clés
- aucune vue globale fiable des besoins
- pipeline business géré à la main
- perte de mémoire candidats et client
- onboarding BM coûteux
- décisions peu documentées
- dépendance excessive à LinkedIn
- risque RGPD

## 3. Objectifs du produit
### 3.1 Objectif principal
Permettre aux boîtes de consultance d’exécuter et piloter l’intégralité du cycle Besoin → Placement, dans un seul outil, avec traçabilité et intelligence cumulative.

### 3.2 Objectifs secondaires
- réduire le reposting manuel
- supprimer le reporting manuel
- accélérer le time-to-placement
- améliorer la qualité des décisions
- capitaliser sur l’intelligence collective
- sécuriser la conformité RGPD
- créer un avantage cumulatif (data moat)

## 4. Principes produit (non négociables)
1. Le Besoin est l’objet racine
2. Tout le business process peut être exécuté dans l’app
3. Chaque action = une donnée = du reporting
4. Le produit s’adapte à l’organisation
5. La mémoire humaine est un actif
6. Transparence interne par défaut
7. RGPD by design
8. Aide à la décision, jamais décision automatique
9. Recommandations explicables, jamais opaques

## 5. Utilisateurs & rôles
### 5.1 Business Manager (BM)
- crée et qualifie les besoins
- gère la relation client
- priorise
- envoie des candidats
- pilote le pipeline business
- documente décisions et feedbacks

### 5.2 Recruteur
- sourcer
- publier des annonces
- contacter des candidats
- gérer pipeline candidats
- documenter interviews

### 5.3 Direction
- visibilité globale
- arbitrage
- dashboards
- gouvernance

### 5.4 Gouvernance
- rôles standards (BM, recruteur, direction)
- permissions configurables à la création utilisateur
- visibilité paramétrable par organisation

## 6. Objets métier (vue synthétique)
- Organisation
- Utilisateur
- Client
- Contact Client
- Besoin (objet racine)
- Candidat (signal)
- Candidat-dans-un-Besoin (pipeline business)
- Interaction Client
- Email / Action
- Interview
- Décision
- Diffusion
- AuditLog

## 7. Le Besoin — objet central end-to-end
### 7.1 Création du besoin
Modes :
- création manuelle
- upload de Job Description (PDF)
- duplication
À l’upload :
- extraction automatique :
  - rôle
  - séniorité
  - outils
  - langues
- pré-remplissage de la fiche besoin

### 7.2 Besoin qualifié (champs requis)
Un besoin est considéré comme qualifié uniquement si :
- budget / rate
- starting date
- séniorité
- langue(s)
- outils / stack
- client
- owner BM
Sans cela :
- impossible de passer en statut “Validé”

### 7.3 Assignation
- le BM assigne un ou plusieurs recruteurs
- les recruteurs peuvent accepter/refuser (selon règles org)
- historique conservé

### 7.4 Pipeline business du besoin
Le besoin contient un pipeline business de placement, paramétrable ou standard.
Stages recommandés
1. Candidats potentiels
2. Contactés
3. À envoyer au client
4. Envoyés
5. En attente réponse client
6. Qualification client planifiée
7. Qualifié par le client
8. Feu vert client
9. Démarré chez le client
10. Lost / Stand-by (avec raison)
UX
- vue Kanban
- drag & drop
- chaque transition :
  - est horodatée
  - peut déclencher des automatisations
  - peut exiger des champs obligatoires

### 7.5 Journal quotidien du besoin
- notes datées
- prix proposés
- feedbacks client
- décisions intermédiaires
- prochaines actions

## 8. Exécution des actions dans l’app (anti-reporting)
### 8.1 Emails clients
Depuis un besoin :
- envoyer un email au client
- choisir un template
- joindre automatiquement :
  - CV candidat
  - fiche profil
- variables dynamiques
Chaque email :
- est envoyé depuis l’app
- est loggé
- est lié au besoin, client et candidat(s)

### 8.2 Emails candidats
- contact depuis l’app (si canal supporté)
- sinon logging manuel obligatoire

### 8.3 Templates
- templates par organisation
- templates :
  - envoi candidat
  - relance client
  - demande consentement RGPD
- variables dynamiques

## 9. Candidats & mémoire organisationnelle
### 9.1 Signal candidat
- identité minimale
- source
- tags
- consentement RGPD
- historique interactions
- notes

### 9.2 Réutilisation
- un candidat peut être lié à plusieurs besoins
- historique visible
- alertes doublons
- mémoire collective transverse

## 10. Recommandations & intelligence contextuelle (Pilier clé)
### 10.1 Principe
La plateforme exploite les données produites par l’activité réelle pour recommander intelligemment, sans jamais décider.

### 10.2 Sources de données
- besoins passés similaires
- candidats évalués (par soi ou autres BMs)
- feedbacks d’entretien
- décisions passées
- préférences clients
- résultats historiques (start, refus, lost)

### 10.3 Cas d’usage
A. À la création d’un besoin
- candidats recommandés automatiquement
- avec justification explicite :
  - “déjà évalué par X”
  - “validé pour besoin similaire”
  - “accepté par client comparable”

B. Dans le sourcing
- candidats internes affichés avant sourcing externe

C. Inter-BM
- visibilité des évaluations croisées
- désilotage de l’intelligence humaine

D. Côté client
- profils historiquement compatibles
- alertes sur profils déjà refusés

### 10.4 Explicabilité
Chaque recommandation affiche :
- critères utilisés
- niveau de confiance
- historique associé
Aucune boîte noire.

## 11. Clients & relation business
### 11.1 Fiche client 360°
- infos générales
- besoins passés & actifs
- candidats proposés
- performances
- maturité relationnelle

### 11.2 Interactions client
- calls
- meetings
- emails clés
- décisions
- incidents
Tout est :
- daté
- catégorisé
- historisé

### 11.3 Organigramme client
- décideurs
- relais
- opérationnels
- relations hiérarchiques

## 12. Interviews & évaluation
- grilles structurées
- recommandations synthétiques
- transcription si consentement
- standardisation via prompt

## 13. Reporting & dashboards
### 13.1 Reporting automatique
Calculé à partir des actions réelles :
- time-to-first-send
- taux conversion par étape
- performance BM / recruteur
- performance client
- taux réutilisation candidats

### 13.2 Dashboards direction
- vision globale
- arbitrages
- goulots
- zéro PowerPoint

## 14. RGPD & conformité
### 14.1 Consentement
- statut par candidat
- email automatique
- preuve conservée

### 14.2 Conservation
- durée configurable
- purge / anonymisation
- droit à l’oubli

## 15. Audit & sécurité
- audit trail complet
- RBAC
- logs immuables
- conformité enterprise

## 16. Hors périmètre assumé
- ATS RH corporate
- paie
- contrats RH
- scoring décisionnel automatique

## 17. KPIs produit
- adoption BM
- taux utilisation recommandations
- réduction sourcing externe
- taux réutilisation candidats
- placements / BM
- satisfaction direction

## 18. Vision long terme
Une plateforme qui apprend de chaque action, valorise l’intelligence collective et devient un actif stratégique irremplaçable pour la consultance.

## 19. Definition of Done (produit)
- un besoin peut être géré sans Excel ni PowerPoint
- le reporting est automatique
- les recommandations sont utiles et explicables
- un nouveau BM comprend un client en < 30 minutes
- RGPD respecté de bout en bout

---

# Architecture & exécution

## 1) Vue macro : architecture en couches
Couche A — Expérience utilisateur (Presentation Layer)
- Web app (BM / recruteur / direction)
- Vues principales : Cockpit, Besoins, Pipeline, Sourcing, Clients, Candidats, Reporting, Admin
- Patterns UX : Table + filtres, Kanban drag&drop, timelines, vues 360°.
Couche B — Domaine métier (Domain Layer)
Ensemble des “domain services” qui encodent les règles du métier consultance :
- Besoin & qualification
- Pipeline business (placement)
- Client & relation business
- Candidat (signal) & mémoire
- Actions (emails, envois, notes) & traçabilité
- Consentement & RGPD
- Recommandations & similarité
- Reporting & KPIs
Couche C — Orchestration & Automations (Workflow Layer)
- Moteur d’automations (ex : n8n) piloté par événements
- Triggers : transitions pipeline, délais dépassés, consentement manquant, assignation, emails envoyés
- Actions : relances, tâches, notifications, demandes de consentement, synchronisations externes.
Couche D — Données (Data Layer)
- Base transactionnelle (objets métier)
- Stockage documents (JD PDF, CV, transcripts)
- Event store / journal d’audit (source de vérité pour reporting)
- Entrepôt analytique (optionnel mais recommandé) pour agrégations.
Couche E — Intelligence (Recommendation & Insights Layer)
- Moteur de recommandation basé sur la mémoire organisationnelle
- “Explainability” intégrée (raisons affichées)
- Score de similarité besoin↔candidat, client↔profil, besoin↔besoin.

## 2) Domaines (bounded contexts) et responsabilités
### 2.1 Besoins (Need Management Context)
Responsabilité : gérer le besoin business de bout en bout.
- Création (manuel / upload JD / duplication)
- Qualification (champs requis, règles de validation)
- Assignation recruteur(s)
- Statut macro du besoin (draft/qualifié/en cours/clos/lost/gelé)
- Notes & logbook du besoin
- Lien client, contacts client, opportunité (si tu l’ajoutes plus tard).
Objets clés :
- Besoin
- BesoinQualification (ou champs sur Besoin)
- AssignationBesoin
- NoteBesoin
- DecisionBesoin

### 2.2 Pipeline Business (Placement Process Context)
Responsabilité : exécuter le process “candidat → envoyé → validé → démarrage”.
- Pipeline Kanban par besoin
- Transitions avec règles & champs obligatoires
- Dates (sent_at, qualified_at, greenlight_at, start_at…)
- Prix/rate proposé et historisé
- Raisons de perte (lost reasons)
Objet clé :
- CandidateInNeed (ou PlacementCandidate) = l’objet de liaison Besoin↔Candidat avec statut pipeline + données business

### 2.3 Candidats & Mémoire (Talent Memory Context)
Responsabilité : stocker “signals” candidats + capitalisation interne.
- Candidat (signal) : identité minimale + tags + sources
- Notes (qualification, feedback, recommandation)
- Historique d’interactions
- Réutilisation inter-besoins (multi-link)
- Déduplication (même email, même linkedin url, etc.)
Objets clés :
- Candidat
- NoteCandidat
- InteractionCandidat (contact / relance / réponse)
- CandidateMerge / DuplicateResolution (si nécessaire)

### 2.4 Sourcing & Diffusion (Sourcing Context)
Responsabilité : sourcing multi-plateformes + diffusion d’offres.
- Recherche interne (mémoire) + externe (plateformes)
- Import de profils externes (en “signal candidat”)
- Publication d’offre (Job posting)
- Traçabilité des canaux
Objets clés :
- Diffusion
- SourceProfile (profil externe non encore internalisé – optionnel)
- SourcingQuery (historique des recherches – optionnel)

### 2.5 Client & Relation (Client Relationship Context)
Responsabilité : conserver la “mémoire business” du client.
- Fiche client 360°
- Interactions client (calls, meetings, emails clés, incidents)
- Indicateur d’intimité relationnelle (qualitatif)
- Organigramme client (contacts + liens)
- Historique de besoins et placements
Objets clés :
- Client
- ContactClient
- InteractionClient
- OrgChartNode / OrgChartEdge (ou structure équivalente)
- ClientPreference (implicite/explicite)

### 2.6 Actions & Communication (Action Execution Context)
Responsabilité : faire “dans l’app” ce qui crée la donnée (anti-reporting).
- Emails au client depuis le besoin (templates + pièces jointes)
- Emails/messages candidats (si supportés) + logging
- Attachements automatiques (CV, fiche profil)
- Templates organisationnels
- Statut envoi (sent/failed/draft)
- Historisation complète
Objets clés :
- Message (email/message)
- Template
- AttachmentLink (référence doc)
- OutboundDeliveryLog

### 2.7 Interviews & Évaluation (Evaluation Context)
Responsabilité : structurer les entretiens et capitaliser.
- Interview (notes structurées)
- Transcript (si consentement)
- Résumé standardisé via prompt (option “insights”)
- Recommandation finale
Objets clés :
- Interview
- Transcript
- InterviewSummary

### 2.8 Consentement & RGPD (Compliance Context)
Responsabilité : s’assurer que chaque usage de donnée perso est conforme.
- Statut consentement (not requested / requested / granted / denied / expired)
- Preuve (timestamp, template version, destinataire)
- Durées de conservation / purge / anonymisation
- Droit à l’oubli (suppression)
- Politiques par organisation (bloquer certaines actions si pas de consentement)
Objets clés :
- ConsentRecord
- DataRetentionPolicy
- ErasureRequest
- ComplianceEvent

### 2.9 Reporting & Analytics (Insights Context)
Responsabilité : calculer KPIs sans saisie manuelle.
- Dashboards direction
- Funnels (envoyé→qualifié→feu vert→start)
- Délais par étape
- Performance par BM/recruteur/client
- Efficacité des canaux
Source de vérité :
- Event store (journal des actions)
- Agrégations calculées (materialized views)

### 2.10 Recommandations & Intelligence (Recommendation Context)
Responsabilité : proposer des candidats/besoins/actions basés sur l’historique.
- Reco candidats à la création d’un besoin
- Reco internes prioritaires avant sourcing externe
- Reco “client compatible”
- Reco next-best-action (relancer client, suggérer profil déjà qualifié)
- Explicabilité obligatoire (why shown)
Objets/logique clés :
- SimilarityIndex (besoin↔besoin, besoin↔candidat)
- RecommendationItem (candidat, action, alerte)
- ExplanationFactors (raisons)

## 3) Modèle de données logique (relations majeures)
Noyau
- Organisation 1—n Utilisateurs
- Organisation 1—n Clients
- Client 1—n Besoins
- Client 1—n InteractionsClient
- Client 1—n ContactsClient
- Besoin 1—n CandidateInNeed
- Candidat 1—n CandidateInNeed (multi-besoins)
- CandidateInNeed 1—n Messages (envois client/candidat liés au placement)
- Besoin 1—n Messages
- Besoin 1—n Diffusions
- CandidateInNeed 0..n Interviews
- Candidat 1—1 ConsentRecord (ou 1—n selon versioning)
- Tout objet critique 1—n AuditLog / EventLog

## 4) Architecture événementielle (clé de ton “zéro reporting”)
### 4.1 Event Store = “journal de vérité”
Chaque action crée un événement immuable. Exemples :
- NeedCreated / NeedQualified / NeedAssigned
- JDUploaded / JDParsed / NeedFieldsUpdated
- CandidateAddedToNeed / CandidateMovedStage
- EmailSentToClient / EmailFailed / DraftCreated
- ClientFeedbackLogged / ClientGreenlight
- CandidateStarted
- ConsentRequested / ConsentGranted / ConsentDenied / ConsentExpired
- InteractionClientLogged
- InterviewCompleted / TranscriptAdded / NotesGenerated
### 4.2 Utilisation des événements
- Reporting : les dashboards lisent l’event store + agrégations
- Automations (n8n) : triggers sur événements + règles
- Reco : modèle de similarité et signaux basés sur l’historique événementiel
- Audit : preuve, conformité, traçabilité

## 5) Gouvernance & permissions (logique d’accès)
### 5.1 RBAC + ABAC léger
- RBAC : rôle principal (BM/Recruteur/Direction)
- ABAC : règles contextuelles (ex: accès si assigné au besoin, si owner client, etc.)
### 5.2 Matrice de permissions (logique)
- BM : créer/qualifier besoins, gérer interactions client, manipuler pipeline, contacter candidats, envoyer candidats au client
- Recruteur : sourcer, contacter candidats, publier annonces, gérer pipeline si assigné
- Direction : tout + paramètres org + dashboards
### 5.3 Exceptions
- “Interactions sensibles” : visibilité restreinte (option org)
- “Clients stratégiques” : accès limité à un groupe (option org)

## 6) Orchestration & automations (n8n) — logique
### 6.1 Déclencheurs (exemples)
- CandidateMovedTo("Envoyé") → create EmailSent event, set sent_at, schedule reminder T+3 jours
- NoClientResponseAfter(X days) → reminder BM + option email template “relance”
- NeedQualified → auto-create tasks “sourcing kickoff”
- ConsentMissing when attaching CV → block or trigger consent email
- CandidateGreenlight → notify direction + update KPI funnel
- CandidateStarted → close need (si policy) + generate placement summary
### 6.2 Sorties (exemples)
- notifications (email/Slack)
- création de tâches
- synchronisation (job boards / ATS / CRM si un jour)
- génération de rapports périodiques

## 7) Documents & pièces jointes (logique)
Types
- JD (PDF) rattachée au Besoin
- CV / portfolio rattaché au Candidat (si consentement et policy)
- transcripts rattachés à Interview
Règles
- stockage avec métadonnées (owner, date, consent policy)
- attachments liés aux messages envoyés (preuve “ce qui a été partagé”)
- purge/anonymisation selon politiques

## 8) Recommandations (logique interne, sans boîte noire)
### 8.1 Entrées
- mots clés du besoin + champs qualifiés
- candidats évalués (notes, interviews, outcomes)
- clients similaires (secteur, préférences, historique)
- résultats passés (feu vert/start vs rejet)
### 8.2 Sorties
- liste de candidats recommandés (interne d’abord)
- raisons explicites :
  - “déjà qualifié par toi”
  - “qualifié par BM X sur besoin similaire”
  - “déjà accepté par client similaire”
  - “skills match + disponibilité”
- alertes :
  - “déjà en discussion sur autre besoin”
  - “déjà refusé par ce client”
### 8.3 Gouvernance reco
- respecter permissions (un BM ne voit que ce qu’il a le droit de voir)
- exclure données sans consentement si policy l’impose

## 9) Flux end-to-end (du besoin au start) — vue logique
1. Besoin créé (upload JD) → parsing → champs proposés
2. Besoin qualifié (budget/date/séniorité/langue/outils) → validé
3. Assignation recruteur(s)
4. Recos internes proposées + sourcing externe si nécessaire
5. Candidats ajoutés au pipeline “Potentiels”
6. Contact candidats (log) → intéressement
7. Candidats “À envoyer” → email client depuis l’app + CV → statut “Envoyé”
8. Feedback client (interaction) → “Qualifié” → “Feu vert”
9. Start date → “Démarré”
10. Reporting automatique + clôture besoin + mémoire organisationnelle enrichie

## 10) Points de vigilance (pour solidifier l’architecture)
1. Ne pas devenir un ATS corporate : rester centré sur le placement consultance
2. Event model propre : sans événements fiables, pas de reporting ni reco
3. Consentement : le consentement doit être “attaché” à chaque usage (email + CV + transcript)
4. Multi-plateformes : prévoir des “fallbacks” loggés si une intégration n’est pas possible
5. Transparence interne : prévoir un mode “sensible” sans casser la valeur collective
