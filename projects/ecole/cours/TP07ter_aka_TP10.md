# TP10 : bouton, web et état partagé

À faire en binôme. Vous réunissez le bouton du TP09 et la LED pilotée par MQTT du TP07bis

## Le but

La LED a maintenant deux commandes : le bouton sur la carte et la page web. Aucune des deux ne sait ce que l'autre a fait. Votre travail : que la page dise toujours la vérité.

À la fin :

- un appui sur le bouton bascule la LED, et la page se met à jour ;
- un clic sur la page bascule la LED, et la page se met à jour ;
- deux pages ouvertes sur deux ordinateurs affichent toujours la même chose.

## Ce qui est libre

Le nom des topics et le format des messages. L'apparence de la page.

## Les étapes

Avancez dans l'ordre. Ouvrez la page sur deux ordinateurs dès l'étape 3 et gardez-les ouvertes jusqu'à la fin.

1. **Dessiner le trajet.** Avant de coder : qui publie les ordres, qui publie l'état, sur quels topics. Dessinez le trajet d'un clic, de la page jusqu'au retour sur la page.

   ```text
   page  --ordre-->  broker  --ordre-->  carte
   page  <--état---  broker  <--état---  carte      bouton --> carte
   ```

2. **Publier l'état.** À chaque changement de la LED, la carte publie son état réel. Vérifiez-le depuis un terminal, avec les ordres console du TP10bis.

   ```cpp
   void publierEtat(const char* origine) {
     char message[64];
     snprintf(message, sizeof(message), "{\"allumee\":%s,\"origine\":\"%s\"}",
              allumee ? "true" : "false", origine);
     mqtt.publish(TOPIC_ETAT, message, true);   // retenu : une page qui arrive le reçoit aussitôt
   }
   ```

3. **Afficher l'état.** La page affiche l'état reçu de la carte, pas le dernier ordre qu'elle a envoyé. Un clic met à jour les deux pages en moins d'une seconde.

   ```js
   // le clic ne touche pas à l'affichage
   bouton.onclick = () => client.publish(TOPIC_ORDRE, "basculer");

   // seul un état reçu de la carte le change
   client.on("message", (topic, contenu) => {
     if (topic === TOPIC_ETAT) afficher(JSON.parse(contenu.toString()));
   });
   ```

4. **Brancher le bouton.** Le bouton du TP09 bascule la LED, avec les mêmes règles : un appui ne bascule qu'une fois, aucun `delay` bloquant. Les deux pages suivent.

   ```cpp
   // appui court reconnu
   allumee = !allumee;
   digitalWrite(LED, allumee);
   publierEtat("bouton");
   ```

5. **Arriver en retard.** Fermez une page, changez l'état, rouvrez-la : elle affiche le bon état immédiatement, sans attendre le prochain changement.
6. **Dire d'où ça vient.** La page indique l'origine du dernier changement : bouton ou web.
7. **Couper le réseau.** Sans Wi-Fi ou sans broker, le bouton commande toujours la LED. Au retour de la connexion, la page rattrape l'état réel sans intervention.

   ```cpp
   // juste après chaque reconnexion au broker
   publierEtat("reconnexion");
   ```

8. **Débrancher la carte.** La page l'annonce, et n'affiche plus la LED comme allumée ou éteinte avec certitude.

   ```js
   if (topic === TOPIC_PRESENCE && contenu.toString() === "hors ligne") {
     // la page ne sait plus : elle l'affiche
   }
   ```

9. **Cliquer dans le vide.** Carte hors ligne, cliquez sur la page, puis rebranchez dix minutes plus tard, ou simulez-le : l'ordre ne s'applique pas par surprise.

   ```js
   client.publish(TOPIC_ORDRE, "basculer", { qos: 0, retain: false });
   ```

10. **Éprouver.** Deux pages, une personne au bouton : enchaînez vingt changements en mélangeant bouton, page A et page B. À la fin, LED et pages sont d'accord. Refaites l'essai en coupant le Wi-Fi de la carte au milieu.

Pendant tout ce temps, la console du TP10bis fonctionne toujours et la carte continue de publier ses valeurs simulées.


## Pour aller plus loin

- L'appui long du TP09 fait clignoter, et la page montre un troisième état : clignotement.
- La page affiche un historique des dix derniers changements, avec leur origine et leur heure.
- Votre collecteur du TP05 enregistre chaque changement d'état.
- Un interrupteur « verrouillage » sur la page désactive le bouton physique, et la carte le signale par un bref clignotement à chaque appui refusé.
