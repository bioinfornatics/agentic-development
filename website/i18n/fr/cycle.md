# Piloter le cycle de développement

Choisissez une tranche cohérente : un résultat que vous pouvez vérifier et reprendre indépendamment. Ne créez pas une tâche par fichier ou par phase.

## Étapes et résultats attendus

| Étape | Action | Résultat attendu |
|---|---|---|
| Research | Établir le contexte produit avant de planifier, puis explorer les sources utiles | Finalité, utilisateurs/résultat, comportement actuel, contraintes, faits et inconnues |
| Plan | Définir le périmètre, les critères, les responsabilités et la vérification | Plan exécutable, dépendances et permissions |
| Implement | Réaliser le plus petit changement cohérent | Diff expliqué, travail préservé et tests ciblés |
| Test | Exécuter les vérifications sur le candidat identifié | Commandes, résultats, environnement et limites |
| Judge | Comparer les preuves, les exigences et les standards | Verdict, constats, score applicable et indépendance |
| Iterate | Corriger un défaut ou résoudre un prérequis | Correction bornée et preuves à reproduire |

Commencez chaque nouvel objectif de développement par Research, même avec une demande claire ou du code familier. Research → Plan → Implement (RPI) évite une planification fondée sur des hypothèses produit non vérifiées. Le coordinateur choisit la prochaine étape et finalise la traçabilité. Réutilisez une recherche après vérification de sa couverture du contexte et de sa fraîcheur ; conservez un plan encore valide. Ne recommencez pas tout le cycle à chaque reprise, mais ne sautez pas une vérification nécessaire.

## Travailler un epic par lots

1. Gardez un seul epic actif d'une session à l'autre ; vous seul décidez d'en changer.
2. Prenez le travail prêt uniquement dans cet epic, par exemple `bd ready --parent <epic>`.
3. Formez le lot avec toutes les tâches prêtes et indépendantes ; la limite de sous-agents de l'hôte fixe sa taille.
4. Donnez à chaque worker une tâche et ses propres fichiers ; le coordinateur possède le lot.
5. Fermez ou libérez chaque tâche du lot avant de prendre le lot suivant.
6. Quand aucune tâche n'est prête, affinez le lot suivant par Research → Plan (une proposition ; l'écriture dans le tracker exige votre autorisation).

## Développer avec un retour rapide

Pour un comportement exécutable :
1. Partez de la spécification ou des critères approuvés ; pour une story, voyez d'abord échouer son test d'acceptation.
2. Écrivez ou réutilisez un test à une interface publique, juste avant le code qu'il guide.
3. Observez un échec qui montre le comportement manquant ou reproduit le défaut (**red**).
4. Réalisez la correction minimale et observez le succès (**green**).
5. Refactorisez dans la tranche sans changer le comportement, puis relancez les mêmes tests.
6. Passez au comportement suivant et aux régressions pertinentes.

Les résultats attendus proviennent de l'exigence ou d'un oracle indépendant, pas du code testé. Une vérification du format documentaire ne prouve pas le comportement d'un agent.

Écrivez les tests comme une documentation vivante : un lecteur qui n'ouvre jamais l'implémentation doit y apprendre la règle. Le nom énonce la règle, la mise en place ne contient que les conditions qui décident du résultat, une seule action s'exécute, et les assertions montrent le résultat et ses effets. Par exemple, `test_site_without_approval_cannot_be_published` utilise un éditeur habilité, si bien que le refus ne peut venir que de l'approbation manquante, et vérifie que le site reste prêt.

Un même chemin n'est pas un nouveau test. Avant d'ajouter un cas qui ne diffère d'un autre que par une valeur d'entrée, vérifiez que le code ou la spécification traite cette valeur différemment. Un cas que la spécification nomme mais que le code ignore vaut la peine d'être écrit : son échec révèle un manque. Voir la [valeur des tests](../../../skills/test/references/test-value.md) (en anglais) pour les règles complètes.

## Lire le bilan de chaque étape

Une réponse courte remplace le bilan complet pour un résultat en lecture seule ou inchangé, ou pour un petit changement vérifié limité à un fichier source et ses tests, sans commit, passation, jugement ni fin de session. Elle indique tout de même l'objectif, le résultat, les preuves, les chemins modifiés et la prochaine action.

Le bilan complet utilise cinq sections, dans cet ordre :
1. **current goal {step: …}** : l'objectif traité et la phase réelle, avec la tâche vérifiée.
2. **roadmap position** : les références vérifiées de roadmap/epic/US, un repère visuel du cycle, la prochaine action et le statut/blocage.
3. **modified files** : les chemins modifiés, ou N/A.
4. **closed tasks** : les identifiants des tâches dont la clôture est confirmée, ou N/A.
5. **explanation** : les actions, raisons, preuves, limites et prochaine porte.

Les états blocked, done et loop again ne sont pas des phases ; ils restent dans roadmap position. N'inventez pas la progression de la roadmap. Si elle est indisponible, indiquez-le et montrez uniquement le cycle connu. Exemple : `Research [reused] → Plan [active] → Implement [pending] → Test [pending] → Judge [pending]`. La roadmap décrit les résultats ; le cycle décrit les phases. Expliquez les transitions hors ordre habituel et leurs prérequis. Les libellés restent fixes ; les valeurs utilisent la langue de l'utilisateur. L'explication conserve les Goals/Non-goals, critères, vérifications et verdict. Un résultat bloqué ou inchangé lors d'un commit, d'une passation, d'un jugement ou d'une fin de session conserve les cinq sections.

Lisez les exigences avant les actions qu'elles gouvernent. Lisez les contrats de sortie commun et de livraison de phase après investigation, avant de rédiger le retour.

Un commit proposé n'a pas de hash. Une session recommandée n'a pas été lancée. Le bilan distingue les fichiers modifiés des fichiers réellement commités.

## Décider, demander et passer au grill

Les agents prennent eux-mêmes les décisions courantes. Avant de vous interroger, ils vérifient si un spécialiste expérimenté pourrait trancher avec le contexte disponible, les sources accessibles et les pratiques établies ; si oui, ils décident, signalent toute hypothèse qui change concrètement le résultat et poursuivent.
Ils ne vous sollicitent que pour une information ou une préférence que vous seul détenez, ou pour votre autorisation, avec la question la plus ciblée, et avancent sur ce qui ne dépend pas de votre réponse.

Quand Plan vous demande d'approuver la spécification d'un epic ou d'une story, ou un plan qui consigne des hypothèses, la même question propose le grill mode : approuver, modifier, ou passer d'abord au grill.
Le grill mode parcourt chaque décision ouverte avec une réponse proposée jusqu'à ce que vous confirmiez que la liste est complète ; il ne démarre jamais sans demande, et vous pouvez le réclamer à tout moment, par exemple *« passe ce plan au grill »*.

## Clore un epic par une revue adversariale

1. Quand l'écriture dans le tracker est autorisée, Plan ajoute une tâche de revue d'epic qui attend chaque tâche d'implémentation de l'epic.
2. Quand il ne reste qu'elle, Judge examine le diff complet de l'epic sous trois angles en lecture seule : code, roadmap et comportement fonctionnel ; chaque angle conteste ses propres conclusions. Les angles s'exécutent comme sous-agents indépendants quand l'hôte le permet ; sinon le verdict reste indéterminé, sauf si vous renoncez à cette indépendance.
3. Chaque constat indique sévérité, critère, preuve et correction ; les constats bloquants passent par Iterate, et seuls les vérifications et angles concernés sont relancés.
4. L'epic se clôt une fois ses critères vérifiés, les constats bloquants résolus et chaque suite assignée à un responsable et suivie, et seulement avec votre autorisation de clôture.

## Viser plus haut sans dériver
Les agents appliquent une passe de profondeur, adaptée du [tutoriel sur l'ambition](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) de Felix Rieseberg, à trois moments : quand Plan rédige une spécification, à chaque rédaction d'un ticket d'epic, de story ou de tâche, et quand Implement démarre un ticket, en prenant ses critères d'acceptation comme mesure.
Ils se demandent quel résultat la demande sert, ce que le livrable doit permettre de faire, ce que ferait un praticien de premier plan et avec quelles méthodes, de quelle matière brute partir, et ce qui, en dehors d'eux-mêmes, prouvera que le résultat est juste.
Une méthode plus profonde ou une vérification plus solide dans le périmètre approuvé s'applique directement. Une idée plus large, comme un instrument durable ou une cible ambitieuse, revient sous forme de proposition dans la question d'approbation ou d'un ticket de suivi ; rien hors du périmètre convenu n'est construit sans votre accord.
Par exemple, pour *« corrige ce crash »*, l'agent le reproduit à partir du vrai rapport de crash, prouve la correction par un test qui échoue d'abord, et propose un suivi pour garder l'application sans crash.

## Juger et corriger sans changer les règles

Figez le candidat et les critères avant le jugement. Les tests sont des preuves, pas une acceptation. Une indépendance requise mais indisponible reste une limite. Choisissez le mode de notation avant l'implémentation ; un score numérique demandé ne disparaît pas parce que la tâche est petite.

Corrigez le défaut le plus précis, puis relancez ses vérifications et les régressions. Conservez les preuves encore valides ; invalidez celles dont les entrées ont changé. Ne baissez pas un seuil et ne supprimez pas un test pour obtenir un succès. Le budget par défaut est de trois tentatives autorisées ; l'attente et le diagnostic ne consomment pas de tentative. En cas de blocage ou de budget épuisé, arrêtez-vous et préparez la transmission. Ne clôturez que le périmètre réellement vérifié et autorisé.

Suite : [gérer tâches, commits et sessions](integrations.md).
