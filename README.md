# 🕸️ Réseau de Conspiration

Un jeu de déduction complexe où vous devez démanteler un réseau criminel en analysant des données et révélant les connexions.

## 🎮 Description du Jeu

Vous êtes un enquêteur chargé de démanteler un réseau criminel international. Utilisez vos compétences d'analyse de données pour :

- 📞 Analyser les communications (appels, emails)
- 💰 Investiguer les transactions financières suspectes
- 🤝 Examiner les réunions et rencontres
- 🕸️ Cartographier le réseau de connexions
- 🎯 Identifier et accuser les criminels

## 🆕 DEUX VERSIONS DISPONIBLES !

### �️ VERSION GRAPHIQUE INTERACTIVE (Recommandée)
Interface moderne avec boutons, couleurs et interactions visuelles !

```bash
python3 conspiracy_network_gui.py
```

### 💻 VERSION TERMINAL CLASSIQUE
Interface textuelle traditionelle pour les puristes du terminal

```bash
python3 conspiracy_network.py
```

## 🚀 Installation et Lancement

```bash
# Aucune dépendance externe requise!
# Fonctionne avec Python 3.6+ standard

# Lancement rapide - Version graphique
python3 conspiracy_network_gui.py

# Lancement rapide - Version terminal  
python3 conspiracy_network.py

# Ou utilisez le launcher interactif
./launcher.sh        # Linux/macOS
launcher.bat         # Windows
```

## 🎯 Objectifs

- **Principal**: Exposer tous les criminels du réseau
- **Secondaire**: Maximiser votre score en analysant efficacement
- **Défi**: Gérer vos points d'investigation avec parcimonie

## 🧠 Mécaniques de Jeu

### 💡 Points d'Investigation
- Ressource limitée pour effectuer des analyses
- Chaque action coûte des points (10-25 points)
- Rechargeable en échangeant des points de score

### 🏆 Système de Score
- Découverte de connexions: +10-15 points
- Patterns suspects détectés: +15-40 points
- Criminel correctement accusé: +100+ points
- Fausse accusation: -50 points

### 🔍 Types d'Analyses

1. **📞 Appels Téléphoniques** (10 pts)
   - Révèle les communications directes
   - Détecte les appels nocturnes suspects
   - Analyse les contenus cryptiques

2. **📧 Emails** (15 pts)
   - Messages normaux et chiffrés
   - Décodage des emails pour plus d'informations
   - Révélation de coordinations

3. **💰 Transactions** (20 pts)
   - Montants suspects (>10k€)
   - Paradis fiscaux et comptes offshore
   - Patterns de blanchiment

4. **🤝 Réunions** (15 pts)
   - Lieux de rencontre suspects
   - Analyse des sujets de discussion
   - Connexions physiques

5. **🕸️ Analyse Réseau** (25 pts)
   - Centralité et influence
   - Détection de communautés
   - Identification des leaders

## 👥 Personnages

### 🔴 Criminels
- **Marcus Volkov** ("Le Parrain") - Chef du réseau
- **Elena Kozlov** ("La Banquière") - Blanchiment d'argent
- **Dmitri Petrov** ("Le Fantôme") - Assassin
- **Sofia Reyes** ("La Messagère") - Communications
- **Viktor Nagy** ("Le Transporteur") - Logistique

### ⚪ Innocents (avec connexions parfois suspectes)
- **Marie Dubois** - Comptable en banque
- **Jean-Pierre Martin** - Journaliste d'investigation
- **Anna Schmidt** - Avocate pénaliste
- **Carlos Rodriguez** - Chauffeur VTC
- **Natasha Ivanova** - Traductrice freelance

## 🛠️ Fonctionnalités Avancées

### 🧮 Algorithmes Utilisés
- **NetworkX** pour l'analyse de graphe (centralité, communautés)
- **Détection de patterns** temporels et comportementaux
- **Analyse de fréquence** des communications
- **Scoring adaptatif** basé sur les preuves

### 🎨 Interface
- Interface textuelle riche avec emojis
- Menu interactif et navigation fluide
- Feedback immédiat sur les découvertes
- Système de progression visuel

### 🔄 Rejouabilité
- Réseau criminel complexe avec multiples chemins de découverte
- Différentes stratégies d'investigation possibles
- Score à optimiser encourage les replays
- Patterns variés à découvrir

## 💡 Conseils Stratégiques

1. **Commencez par les transactions** - Elles révèlent souvent les connexions les plus importantes
2. **Décryptez les emails** - Informations cruciales mais coûteuses
3. **Utilisez l'analyse réseau** - Identifie les personnages clés
4. **Accusez avec prudence** - Les erreurs coûtent cher
5. **Gérez vos points** - Ne les gaspillez pas trop tôt

## 🏆 Conditions de Victoire

- **Victoire Totale**: Tous les criminels exposés
- **Succès Partiel**: 80%+ des criminels identifiés
- **Score Optimal**: Maximiser les points tout en minimisant les erreurs

## 🔧 Fonctionnalités Techniques

- **Pas de dépendances externes** (utilise uniquement la bibliothèque standard Python)
- **Gestion d'erreurs robuste**
- **Interface utilisateur intuitive**
- **Sauvegarde automatique du progrès** (dans la session)
- **Système de patterns adaptatif**

---

**Prêt à démanteler le réseau criminel ? Lancez le jeu et montrez vos talents d'enquêteur !** 🕵️‍♂️
