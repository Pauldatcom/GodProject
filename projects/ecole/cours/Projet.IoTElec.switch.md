# Projet : le réseau météo

Projet de la journée. Chacun construit sa station sur son ESP32. **Team A** et **Team B** construisent chacune un **hub** sur leur Raspberry Pi en s'inpirant du code sur le Raspberry Pi 3 : le broker, la base, et l'interface d'administration du réseau.

## Objectif

"Un vrai produit" : une station sort de sa boîte sans rien connaître, on la configure depuis un téléphone, elle demande à rejoindre un réseau, un administrateur l'accepte, et elle se met à mesurer. On peut la renommer, la suspendre, la supprimer, et la remettre à zéro pour la donner à quelqu'un d'autre.

À la fin :
- aucune station n'a de nom de Wi-Fi, de mot de passe ou d'adresse de hub dans son code ;
- une station neuve se configure par une page web qu'elle sert elle-même ;
- elle ne publie des mesures qu'après avoir été acceptée par le hub ;
- elle mesure la température et l'humidité, et six LED montrent d'un coup d'œil dans quelle tranche se trouve chacune ;
- un bouton permet de forcer une mesure, et de remettre la station à zéro en le maintenant ;
- le hub permet de créer, consulter, modifier et supprimer les stations ;
- une station remise à zéro peut rejoindre l'autre hub sans être reflashée.

## Ce qui est libre

Le protocole, tant que toute la promo applique le même. L'apparence de la page de configuration et du hub. La façon dont les LED signalent l'état de la station. Les technologies du hub. Tout ce que vous ajoutez une fois le parcours complet.

## Le protocole : à vous de l'écrire

Personne ne vous donne les topics ni les messages. Avant d'écrire une ligne de code, toute la promo, stations et hubs réunis, rédige **une seule spécification**, sur une page partagée. Une station doit pouvoir passer d'un hub à l'autre : les deux hubs et toutes les stations appliquent donc exactement la même.

La spécification doit répondre à tout ceci :

- ce qui identifie une station de façon unique et définitive, alors que son nom peut changer ;
- comment une station demande à rejoindre le réseau, et ce que contient sa demande ;
- comment le hub lui répond, et toutes les réponses possibles : acceptée, refusée, suspendue, supprimée ;
- comment le hub envoie à une station son nom, son lieu et son intervalle ;
- comment une station annonce qu'elle est en ligne, et comment le réseau apprend qu'elle ne l'est plus ;
- le format d'une mesure : champs, unités, nombre de décimales, format de l'heure ;
- les ordres que le hub peut donner, dont au minimum : se faire repérer dans la salle, se remettre à zéro ;
- pour chaque topic : qui a le droit d'y publier, si le message est retenu, et avec quelle qualité de service.

Les règles :

- Tout est en anglais : topics, champs des messages, valeurs, et dans votre code les noms de variables, de fonctions et les commentaires.
- La spécification porte un numéro de version. Toute modification en cours de journée passe par un accord entre les deux hubs et est annoncée à toute la promo.
- Ce qui n'est pas écrit dans la spécification n'existe pas : en cas de désaccord entre une station et un hub, c'est le texte qui tranche.
- L'heure d'une mesure est obtenue par la station elle-même auprès d'un serveur NTP. Le hub ne l'ajoute pas à sa place.

## Le matériel de chaque station

Imposé, identique pour tous : un capteur DHT11, six LED avec leur résistance, un bouton.

Trois LED pour la température, trois pour l'humidité. Une seule LED allumée par mesure, mise à jour à chaque lecture :

| | LED bleue | LED verte | LED rouge |
| --- | --- | --- | --- |
| Température | moins de 15 °C | de 15 °C à moins de 25 °C | 25 °C et plus |
| Humidité | moins de 40 % | de 40 % à moins de 60 % | 60 % et plus |

Le bouton :

| Geste | Effet |
| --- | --- |
| Appui court | Mesure immédiate : les LED se mettent à jour et, si la station est acceptée, la mesure est publiée |
| Appui maintenu 5 secondes | Remise à zéro : la station efface tout et redevient neuve |

Les états d'une station, que ses LED doivent permettre de distinguer sans moniteur série (clignotements, chenillard, à vous de choisir) :

| État | Ce que fait la station |
| --- | --- |
| Non configurée | Elle ouvre son point d'accès et sert sa page de configuration |
| Connexion | Elle essaie de joindre le Wi-Fi puis le hub |
| En attente | Elle a envoyé sa demande et attend la réponse |
| Acceptée | Elle mesure et publie |
| Suspendue ou refusée | Elle reste connectée mais ne publie aucune mesure |

## Les étapes : les stations

Avancez dans l'ordre. Chaque étape se teste seule. Les étapes 1 à 7 ne dépendent pas du protocole : commencez-les pendant que la spécification se termine.

### La mémoire

1. **Écrire, redémarrer, relire.** L'ESP32 a une mémoire qui survit au débranchement. Un programme d'essai y range un texte, redémarre, et le relit.
2. **Remettre à zéro.** Un appui maintenu cinq secondes sur le bouton efface tout et redémarre. Les LED préviennent pendant l'appui, pour qu'on puisse renoncer en relâchant. Un appui court ne déclenche jamais de remise à zéro.

### La configuration

3. **Ouvrir un point d'accès.** Sans configuration enregistrée, la station crée son propre Wi-Fi, avec un nom qui la distingue de toutes les autres. Connectez-y votre téléphone.
4. **Servir une page.** Depuis le navigateur du téléphone, à l'adresse de la station, un formulaire s'affiche : nom du Wi-Fi, mot de passe, adresse du hub, port, nom de la station, lieu.

5. **Enregistrer le formulaire.** Les valeurs envoyées sont vérifiées, rangées en mémoire, puis la station redémarre. Un champ vide ou un port qui n'est pas un nombre est refusé avec un message clair.
6. **Démarrer selon la mémoire.** Au démarrage : configuration présente, la station rejoint le Wi-Fi ; absente, elle ouvre son point d'accès. Plus aucun secret dans le code.
7. **Survivre à une mauvaise configuration.** Mot de passe faux, hub injoignable : la station ne reste pas bloquée pour toujours. Elle rouvre sa page, sans effacer ce qu'elle sait, pour qu'on corrige.

### L'admission

8. **Demander à entrer.** Connectée au hub, la station publie sa demande et passe en attente. Tant qu'elle n'a pas de réponse, elle la renouvelle de temps en temps. Tant que le hub n'existe pas, jouez son rôle depuis un terminal, en suivant la spécification à la lettre.
9. **Suivre la décision.** La station s'abonne à son admission et change d'état à chaque message : acceptée, refusée, suspendue. Quand elle est supprimée, elle oublie son admission et redevient une station en attente.
10. **Appliquer sa configuration.** Le hub peut changer le nom, le lieu et l'intervalle. La station applique ce qu'elle reçoit et le garde en mémoire.

### Les mesures

11. **Se mettre à l'heure.** Dès que le Wi-Fi est joint, la station demande l'heure à un serveur NTP. Elle n'a pas d'horloge : sans réponse, elle ne connaît pas l'heure, et elle ne publie aucune mesure tant qu'elle ne la connaît pas. Le moniteur série annonce l'heure obtenue.
12. **Câbler et vérifier.** Réalisez le schéma complet dans Wokwi, puis câblez carte débranchée : capteur, six LED, bouton. Un programme de vérification allume les LED une par une et affiche l'état du bouton.
13. **Afficher les tranches.** À chaque lecture, la bonne LED de température et la bonne LED d'humidité s'allument, que la station soit acceptée ou non. Vérifiez les limites : 15 °C tout juste allume la verte, 25 °C tout juste allume la rouge. Une lecture ratée n'allume aucune tranche et se voit.
14. **Mesurer et publier.** Température et humidité, seulement dans l'état acceptée. Lecture ratée jamais publiée, heure de la mesure dans le message.
15. **Mesurer sur demande.** Un appui court déclenche une mesure immédiate, sans attendre l'intervalle et sans le décaler.

16. **Obéir aux ordres.** L'ordre de repérage fait clignoter toutes les LED dix secondes sans rien bloquer, puis l'affichage des tranches reprend. L'ordre de remise à zéro fait la même chose que l'appui long : la station efface tout et redevient neuve.

### L'épreuve

17. **Changer de main.** Remettez votre station à zéro et donnez-la à un voisin, sans câble USB ni ordinateur : il doit la configurer depuis son téléphone et la faire accepter sur l'autre hub.
18. **Résister.** Coupure de courant au milieu de l'enregistrement du formulaire, hub redémarré, admission retirée pendant une mesure, formulaire rempli avec n'importe quoi : la station se remet toujours dans un état connu.

## Les étapes : Team A et Team B

Chaque équipe construit son hub. Le langage est libre.

1. **Installer le broker.** Mosquitto sur le Raspberry Pi, joignable par toute la salle. Les deux équipes participent à la rédaction de la spécification et en sont les gardiennes. Affichez l'adresse et le port au tableau : ce sont eux que les étudiants taperont dans le formulaire de leur station.
2. **Créer la base.** Une table des stations, une table des mesures.
3. **Recevoir les demandes.** Un programme s'abonne aux demandes. Une demande d'une station inconnue crée une ligne au statut « en attente ». Une demande répétée ne crée pas de doublon.

4. **Lister.** Une page d'administration affiche toutes les stations, les demandes en attente en premier : identifiant, nom, lieu, statut, dernière fois vue.
5. **Accepter ou refuser.** Un clic change le statut dans la base et publie la décision à la station, avec sa configuration.
6. **Modifier.** Depuis la page d'une station : changer son nom, son lieu, son intervalle ; la suspendre et la réactiver. Chaque changement arrive à la station.
7. **Supprimer.** Deux façons : retirer la station du réseau, ou la retirer et lui ordonner de se remettre à zéro. Après suppression, plus rien ne traîne sur le broker à son sujet, et la même carte peut refaire une demande.
8. **Créer à la main.** L'administrateur peut aussi enregistrer une station à l'avance, par son identifiant : quand elle fera sa demande, elle sera acceptée d'office.
9. **Enregistrer les mesures.** Seules celles des stations acceptées entrent dans la base, avec l'heure donnée par la station. Une mesure d'une station inconnue, refusée ou suspendue est écartée et signalée, tout comme une mesure sans heure ou datée de 1970.
10. **Montrer le réseau.** Un tableau de bord projeté : les stations acceptées avec leur température, leur humidité, la couleur de chaque tranche et leur état, une courbe par station, la moyenne de la salle.
11. **Fermer la porte.** L'administration demande un mot de passe. Sur le broker, une station ne peut pas publier l'admission ou la configuration d'une autre, ni la sienne.
12. **Vérifier la conformité.** Le hub signale toute station qui ne respecte pas la spécification : topic inconnu, champ manquant, valeur hors format. La liste des fautives est affichée.
13. **Accueillir les transfuges.** Les stations remises à zéro qui arrivent de l'autre hub sont prises en charge sans redémarrage.

## Pas d'« AI slop »

Vous avez le droit d'utiliser une IA. Vous n'avez pas le droit de rendre ce qu'elle produit sans y toucher. Ces points comptent dans l'évaluation, autant que le fonctionnement.

### Les interfaces

- La page de configuration et le hub ne ressemblent pas à une page générée : pas de dégradé violet, pas d'emojis en guise d'icônes, pas de cartes arrondies avec ombre partout, pas de slogan ni de texte de remplissage.
- Chaque élément affiché sert à quelque chose. Si vous ne savez pas dire à quoi sert un bouton, un compteur ou un graphique, il disparaît.
- Les textes sont les vôtres, courts et exacts : un message d'erreur dit ce qui ne va pas et quoi faire.
- La page de configuration se lit sur un téléphone, d'une seule main, sans zoomer.

### Le code

- Pas de code mort : aucune fonction jamais appelée, aucune variable inutilisée, aucun bloc commenté « au cas où ».
- Pas de commentaire qui répète la ligne qu'il précède. Un commentaire explique pourquoi, pas quoi.
- Pas de traitement d'erreur de façade : un cas d'erreur prévu dans le code a été provoqué et observé au moins une fois.
- Pas de bibliothèque ajoutée sans raison. Vous savez dire ce que fait chacune.
- Chaque membre de l'équipe peut expliquer n'importe quelle ligne de son dépôt, à l'oral, sans ordinateur.

### Les documents

- Le README est écrit par vous : pas de liste de « fonctionnalités » à emojis, pas de paragraphe qui ne dit rien, pas de section vide.
- Les schémas sont faits par vous et correspondent à ce qui est réellement câblé et réellement codé. Un schéma généré, faux ou jamais mis à jour vaut moins que pas de schéma.
- Les chiffres annoncés ont été mesurés, et vous dites comment.

## Le rendu

À déposer sur **Hetic Learn** avant la fin de la journée, un dépôt par station et un par hub.

Pour chaque station :

- le code du firmware, sans aucun secret ;
- le schéma de câblage, exporté de Wokwi, avec le nom de chaque broche ;
- des photos du montage réel : une vue d'ensemble, et une vue rapprochée où l'on peut suivre chaque fil ;
- un schéma de fonctionnement : les états de la station et ce qui fait passer de l'un à l'autre ;
- un README : comment configurer la station à partir de zéro, ce que montrent les LED, ce que fait le bouton.

Pour chaque hub :

- le code du hub et la configuration du broker, sans aucun secret ;
- un schéma de fonctionnement du réseau : qui parle à qui, sur quels topics, dans quel sens ;
- un schéma du parcours d'une station, de la demande à la suppression ;
- le schéma de la base ;
- des captures de l'administration et du tableau de bord pendant la démonstration ;
- un README : comment remonter le hub sur un Raspberry Pi vierge.

Pour toute la promo, déposée par les deux équipes hub :

- la spécification du protocole, dans sa dernière version, avec l'historique de ses changements.

## La démonstration finale

Devant la salle, sans ordinateur côté station :

1. On souffle sur une station : sa LED d'humidité change de tranche, et le tableau de bord suit.
2. La station est remise à zéro par un appui maintenu.
3. Un étudiant tiré au sort la configure depuis son téléphone, vers le hub de l'équipe adverse.
4. Sa demande apparaît sur le hub. L'administrateur l'accepte : les mesures arrivent.
5. L'administrateur la renomme et change son intervalle : la station suit.
6. Il la suspend : les mesures s'arrêtent. Il la réactive : elles reprennent.
7. Il la supprime avec remise à zéro : le point d'accès de la station réapparaît sur le téléphone.
