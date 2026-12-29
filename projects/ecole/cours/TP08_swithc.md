# TP08 : une LED

## Le but

Faire clignoter une LED que vous avez câblée vous-mêmes, en sachant justifier chaque composant du montage.

À la fin :

- une LED externe et sa résistance sont câblées sur une broche de l'ESP32 ;
- la LED clignote au rythme que vous décidez ;
- vous avez un schéma, un calcul et une mesure qui se confirment l'un l'autre.

## Ce qui est libre

La couleur de la LED, la broche, l'environnement de développement.

## Les étapes

Avancez dans l'ordre. Le schéma se fait dans le simulateur, le câblage réel toujours carte débranchée.

1. **Réaliser le schéma.** Avant de toucher à la plaque, montez le circuit dans Wokwi ou Tinkercad : la carte, la broche choisie, la résistance, la LED, la masse. Le schéma est terminé quand chaque fil part d'une broche que vous savez nommer.
2. **Calculer.** Trouvez la valeur de la résistance à partir de la tension de la broche, de celle de la LED et du courant visé. Prenez la valeur la plus proche dans le kit.

   ```text
   R = (U_broche - U_LED) / I
   exemple : (3,3 V - 2,0 V) / 0,010 A = 130 Ω
   ```

3. **Câbler.** Carte débranchée, montez le circuit en suivant votre schéma. Faites vérifier le sens de la LED par votre binôme avant de rebrancher.
4. **Allumer.** Un premier programme allume la LED en continu. Si elle reste éteinte, cherchez dans cet ordre : sens de la LED, rangée de la plaque, numéro de broche.

   ```cpp
   const int LED = 25;

   void setup() { pinMode(LED, OUTPUT); digitalWrite(LED, HIGH); }
   void loop()  {}
   ```

5. **Mesurer.** Au multimètre, LED allumée : la tension aux bornes de la LED, celle aux bornes de la résistance, et le courant dans le circuit. Comparez les trois valeurs à votre calcul.
6. **Clignoter.** La LED clignote une fois par seconde. La durée allumée et la durée éteinte sont deux réglages séparés, en tête de programme.

   ```cpp
   const unsigned long DUREE_ALLUMEE = 500;
   const unsigned long DUREE_ETEINTE = 500;
   ```

7. **Battre.** Une deuxième version reproduit un battement de cœur : deux éclats brefs, une pause.
8. **Clignoter sans attendre.** Une troisième version clignote sans aucun appel à `delay`. Pour prouver l'intérêt, elle écrit aussi une ligne dans le moniteur série toutes les 100 ms pendant que la LED clignote.

   ```cpp
   unsigned long dernier = 0;
   bool allumee = false;

   void loop() {
     if (millis() - dernier >= 500) {
       dernier = millis();
       allumee = !allumee;
       digitalWrite(LED, allumee);
     }
     // le reste du programme continue de tourner ici
   }
   ```


## Pour aller plus loin

- La LED s'allume et s'éteint progressivement.
- Trois LED forment un feu tricolore.
- Le rythme du clignotement se règle en tapant une valeur dans le moniteur série.
- Un message court est émis en morse.
