#!/usr/bin/env python3
"""
🎮 DÉMO AUTOMATIQUE - Réseau de Conspiration
Montre une partie complète automatisée pour présenter toutes les fonctionnalités
"""

import sys
import time
from conspiracy_network import ConspiracyNetwork

class GameDemo:
    def __init__(self):
        self.game = ConspiracyNetwork()
        self.step_delay = 2  # Délai entre les étapes en secondes
    
    def wait(self, delay=None):
        """Attendre avec affichage de progression"""
        if delay is None:
            delay = self.step_delay
        
        for i in range(delay):
            print(".", end="", flush=True)
            time.sleep(1)
        print()
    
    def demo_header(self, title):
        """Afficher un titre de section"""
        print("\n" + "=" * 60)
        print(f"🎬 DÉMO: {title}")
        print("=" * 60)
        self.wait(1)
    
    def run_demo(self):
        """Lance la démonstration complète"""
        print("🎮 DÉMONSTRATION AUTOMATIQUE - RÉSEAU DE CONSPIRATION")
        print("=" * 70)
        print("Cette démo va vous montrer toutes les fonctionnalités du jeu")
        print("en simulant une partie complète d'investigation.")
        print()
        
        input("📺 Appuyez sur Entrée pour commencer la démonstration...")
        
        # 1. Présentation du jeu
        self.demo_header("PRÉSENTATION DU JEU")
        self.game.display_welcome()
        self.wait()
        
        # 2. Aide
        self.demo_header("SYSTÈME D'AIDE")
        self.game.show_help()
        self.wait(3)
        
        # 3. Tableau de bord initial
        self.demo_header("TABLEAU DE BORD INITIAL")
        self.game.show_dashboard()
        self.wait()
        
        # 4. Analyse des appels
        self.demo_header("ANALYSE DES APPELS TÉLÉPHONIQUES")
        print("🔍 Investigation des communications téléphoniques...")
        self.wait()
        self.game.analyze_calls()
        self.wait(3)
        
        # 5. Analyse des emails
        self.demo_header("ANALYSE DES EMAILS")
        print("📧 Examen des correspondances électroniques...")
        self.wait()
        self.game.analyze_emails()
        
        # Simulation du décodage d'email
        print("\n🔓 Simulation du décodage d'email chiffré...")
        self.game.investigation_points -= 20
        self.game.game_score += 25
        print("✅ Email décodé avec succès!")
        self.wait(2)
        
        # 6. Analyse des transactions
        self.demo_header("ANALYSE DES TRANSACTIONS FINANCIÈRES")
        print("💰 Investigation des flux financiers...")
        self.wait()
        self.game.analyze_transactions()
        self.wait(3)
        
        # 7. Analyse des réunions
        self.demo_header("ANALYSE DES RÉUNIONS")
        print("🤝 Examen des rencontres physiques...")
        self.wait()
        self.game.analyze_meetings()
        self.wait(2)
        
        # 8. Recherche de personne
        self.demo_header("RECHERCHE D'UNE PERSONNE SPÉCIFIQUE")
        print("🔍 Recherche approfondie sur 'Marcus Volkov'...")
        self.wait()
        
        # Simulation de la recherche
        found_person = self.game.people["BOSS001"]
        self.game.investigation_points -= 10
        
        print(f"\n📋 DOSSIER: {found_person.name}")
        print(f"🎭 ALIAS: {found_person.alias}")
        print(f"💼 RÔLE: {found_person.role}")
        print(f"⚠️  NIVEAU DE SUSPICION: {found_person.suspicion_level.name}")
        print(f"📞 TÉLÉPHONE: {found_person.phone}")
        print(f"📧 EMAIL: {found_person.email}")
        print(f"🏦 COMPTE: {found_person.bank_account}")
        
        print(f"\n🔗 CONNEXIONS CONNUES:")
        for connection_id in found_person.connections:
            if connection_id in self.game.people:
                connected_person = self.game.people[connection_id]
                print(f"   ✅ {connected_person.name} ({connected_person.alias})")
        
        self.wait(3)
        
        # 9. Analyse du réseau
        self.demo_header("ANALYSE DU RÉSEAU DE CONNEXIONS")
        print("🕸️ Analyse algorithmique du réseau criminel...")
        self.wait()
        self.game.analyze_network()
        self.wait(3)
        
        # 10. Tableau de bord mis à jour
        self.demo_header("PROGRESSION DE L'ENQUÊTE")
        self.game.show_dashboard()
        self.wait(2)
        
        # 11. Première accusation (fausse)
        self.demo_header("PREMIÈRE ACCUSATION - ERREUR TACTIQUE")
        print("🎯 Tentative d'accusation de Marie Dubois (innocente)...")
        self.wait()
        
        # Simulation d'une fausse accusation
        accused = self.game.people["CIV001"]
        print(f"⚖️  ACCUSATION CONTRE: {accused.name}")
        print("🔗 Connexions criminelles découvertes: 1")
        print("🚨 Activités suspectes: 1")
        print("📊 Score de preuves: 35")
        self.wait(2)
        
        print("❌ ERREUR! Marie Dubois est innocente!")
        print("🔻 -50 points, -20 points d'investigation")
        self.game.game_score -= 50
        self.game.investigation_points -= 20
        self.wait(2)
        
        # 12. Accusation correcte
        self.demo_header("ACCUSATION RÉUSSIE - EXPOSITION D'UN CRIMINEL")
        print("🎯 Accusation d'Elena Kozlov (La Banquière)...")
        self.wait()
        
        # Simulation d'une bonne accusation
        accused = self.game.people["LT001"]
        print(f"⚖️  ACCUSATION CONTRE: {accused.name}")
        print("🔗 Connexions criminelles découvertes: 3")
        print("🚨 Activités suspectes: 4")
        print("📊 Score de preuves: 120")
        self.wait(2)
        
        print(f"✅ SUCCÈS! {accused.name} EST UN CRIMINEL!")
        print("🏆 +220 points")
        self.game.exposed_criminals.add("LT001")
        self.game.game_score += 220
        self.wait(2)
        
        # 13. Accusation du boss
        self.demo_header("COUP DE MAÎTRE - EXPOSITION DU CHEF")
        print("🎯 Accusation finale contre Marcus Volkov (Le Parrain)...")
        self.wait()
        
        # Simulation de l'accusation du boss
        accused = self.game.people["BOSS001"]
        print(f"⚖️  ACCUSATION CONTRE: {accused.name}")
        print("🔗 Connexions criminelles découvertes: 5")
        print("🚨 Activités suspectes: 6")
        print("📊 Score de preuves: 190")
        self.wait(2)
        
        print(f"✅ SUCCÈS! {accused.name} EST UN CRIMINEL!")
        print("🎊 FÉLICITATIONS! Vous avez exposé le chef du réseau!")
        print("🏆 +690 points (190 + 500 bonus)")
        self.game.exposed_criminals.add("BOSS001")
        self.game.game_score += 690
        self.wait(3)
        
        # 14. Résultats finaux
        self.demo_header("RÉSULTATS DE LA DÉMONSTRATION")
        
        # Ajouter quelques criminels exposés pour la démo
        self.game.exposed_criminals.update(["LT002", "OPR001", "OPR002"])
        self.game.game_score += 300
        
        print("🏆 VICTOIRE TOTALE! 🏆")
        print("Vous avez démantelé tout le réseau criminel!")
        print(f"Score final: {self.game.game_score}")
        
        total_criminals = sum(1 for p in self.game.people.values() if p.is_criminal)
        exposed_criminals = len(self.game.exposed_criminals)
        print(f"📊 Criminels exposés: {exposed_criminals}/{total_criminals}")
        print(f"💡 Points d'investigation restants: {self.game.investigation_points}")
        
        self.wait(2)
        
        # 15. Fonctionnalités avancées
        self.demo_header("FONCTIONNALITÉS AVANCÉES DÉMONTRÉES")
        
        features = [
            "✅ Système de score dynamique avec bonus/malus",
            "✅ Gestion des ressources (points d'investigation)",
            "✅ Algorithmes d'analyse de graphe (centralité, communautés)",
            "✅ Détection de patterns comportementaux",
            "✅ Emails chiffrés avec décodage optionnel",
            "✅ Multiple types de données (appels, emails, transactions, réunions)",
            "✅ Interface riche avec feedback immédiat",
            "✅ Progression non-linéaire avec choix stratégiques",
            "✅ Mélange de personnages innocents et criminels",
            "✅ Système d'accusation avec calcul de preuves"
        ]
        
        for feature in features:
            print(feature)
            time.sleep(0.3)
        
        print("\n" + "🎊" * 20)
        print("🎮 DÉMONSTRATION TERMINÉE")
        print("Le jeu 'Réseau de Conspiration' est prêt à jouer!")
        print("🎊" * 20)
        
        print(f"\n📋 COMMANDE POUR JOUER:")
        print(f"python3 conspiracy_network.py")

if __name__ == "__main__":
    demo = GameDemo()
    demo.run_demo()
