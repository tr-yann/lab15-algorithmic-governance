# Deterministic decision trace and override assurance / Traçabilité des décisions déterministes et assurance des dérogations

## English

The engine evaluates versioned rules using exact scalar equality only. It does not infer, learn, estimate probabilities or use statistical/model-based decision systems. Every rule has a unique ID, integer priority, mandatory flag, explicit conditions, outcome and rationale. Missing facts are visible in the evaluation trace; no match defaults to REVIEW. Conflicting rules at equal precedence also default to REVIEW.

Mandatory rules take precedence over ordinary rules and cannot be bypassed by an override. A non-mandatory outcome may be changed only through a time-bounded override that records the actor, independent approver, reason, timestamp, expiry and revised outcome. The engine rejects expired/future overrides and attempts to bypass mandatory outcomes.

The output includes the policy version, SHA-256 policy digest, facts, rule-by-rule evaluation, selected rules, outcome, override record and decision digest. The digest supports integrity checking; it is not a digital signature, trusted timestamp or proof that the facts were true. Production use requires authenticated identity, immutable external logging, access segregation, retention, privacy controls, appeals and independent policy review.

The model does not determine whether a decision is lawful, fair or substantively correct. Human accountability and applicable legal safeguards remain necessary.

## Français

Le moteur évalue des règles versionnées en utilisant uniquement l'égalité exacte de valeurs scalaires. Il ne réalise aucune inférence, aucun apprentissage, aucune estimation probabiliste et n'utilise aucun système de décision statistique ou fondé sur un modèle. Chaque règle possède un identifiant unique, une priorité entière, un indicateur obligatoire, des conditions explicites, un résultat et une justification. Les faits manquants apparaissent dans la trace d'évaluation ; l'absence de correspondance conduit par défaut à REVIEW. Les règles contradictoires de même priorité conduisent également à REVIEW.

Les règles obligatoires priment sur les règles ordinaires et ne peuvent pas être contournées par une dérogation. Un résultat non obligatoire ne peut être modifié que par une dérogation limitée dans le temps qui consigne l'auteur, l'approbateur indépendant, le motif, l'horodatage, l'expiration et le résultat révisé. Le moteur rejette les dérogations expirées ou futures ainsi que les tentatives de contournement des règles obligatoires.

La sortie inclut la version de la politique, son empreinte SHA-256, les faits, l'évaluation de chaque règle, les règles sélectionnées, le résultat, la dérogation et l'empreinte de décision. L'empreinte contribue au contrôle d'intégrité ; elle ne constitue ni une signature numérique, ni un horodatage de confiance, ni une preuve de véracité des faits. Un usage en production exige une identité authentifiée, une journalisation externe inaltérable, une séparation des accès, des règles de conservation, des contrôles de confidentialité, des voies de recours et une revue indépendante des politiques.

Le modèle ne détermine pas si une décision est licite, équitable ou correcte sur le fond. La responsabilité humaine et les garanties juridiques applicables restent nécessaires.
