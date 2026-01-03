#!/usr/bin/env python3
"""
🕸️ RÉSEAU DE CONSPIRATION 🕸️
Un jeu de déduction où vous devez démanteler un réseau criminel
en analysant des données et révélant les connexions.

Auteur: GitHub Copilot
Date: Novembre 2025
"""

import random
import json
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Set
from dataclasses import dataclass
from enum import Enum
import os
import time
from collections import defaultdict, deque

class ActivityType(Enum):
    CALL = "call"
    EMAIL = "email"
    TRANSACTION = "transaction"
    MEETING = "meeting"

class SuspicionLevel(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4

@dataclass
class Person:
    id: str
    name: str
    alias: str
    role: str
    suspicion_level: SuspicionLevel
    phone: str
    email: str
    bank_account: str
    is_criminal: bool
    connections: List[str]

@dataclass
class Activity:
    id: str
    activity_type: ActivityType
    timestamp: datetime
    from_person: str
    to_person: str
    content: str
    amount: float = 0.0
    location: str = ""
    encrypted: bool = False

class SimpleGraph:
    """Graph simple pour remplacer NetworkX"""
    def __init__(self):
        self.nodes = {}
        self.edges = defaultdict(list)
    
    def add_node(self, node_id, **attrs):
        self.nodes[node_id] = attrs
    
    def add_edge(self, node_a, node_b):
        self.edges[node_a].append(node_b)
        self.edges[node_b].append(node_a)
    
    def betweenness_centrality(self):
        """Calcul simple de centralité"""
        centrality = {}
        for node in self.nodes:
            centrality[node] = len(self.edges[node]) / max(1, len(self.nodes) - 1)
        return centrality
    
    def find_communities(self):
        """Détection simple de communautés"""
        visited = set()
        communities = []
        
        for node in self.nodes:
            if node not in visited:
                community = self._dfs_community(node, visited)
                if len(community) > 1:
                    communities.append(community)
        
        return communities
    
    def _dfs_community(self, start, visited):
        """DFS pour trouver une communauté"""
        stack = [start]
        community = []
        
        while stack:
            node = stack.pop()
            if node not in visited:
                visited.add(node)
                community.append(node)
                for neighbor in self.edges[node]:
                    if neighbor not in visited:
                        stack.append(neighbor)
        
        return community

class ConspiracyNetwork:
    def __init__(self):
        self.people: Dict[str, Person] = {}
        self.activities: List[Activity] = {}
        self.graph = SimpleGraph()
        self.discovered_connections: Set[Tuple[str, str]] = set()
        self.exposed_criminals: Set[str] = set()
        self.game_score = 0
        self.investigation_points = 100
        
        # Générer le réseau criminel
        self._generate_criminal_network()
        self._generate_activities()
        
    def _generate_criminal_network(self):
        """Génère un réseau criminel complexe avec des innocents"""
        
        # Criminels principaux
        criminals = [
            Person("BOSS001", "Marcus Volkov", "Le Parrain", "Chef du réseau", 
                   SuspicionLevel.CRITICAL, "+33612345678", "mvolkov@darkmail.com", 
                   "FR7612345678901234567890123", True, []),
            Person("LT001", "Elena Kozlov", "La Banquière", "Blanchiment d'argent", 
                   SuspicionLevel.HIGH, "+33687654321", "ekozlov@finance-corp.com", 
                   "FR7698765432109876543210987", True, []),
            Person("LT002", "Dmitri Petrov", "Le Fantôme", "Assassin", 
                   SuspicionLevel.HIGH, "+33698765432", "d.petrov@secure-mail.ru", 
                   "FR7611111111111111111111111", True, []),
            Person("OPR001", "Sofia Reyes", "La Messagère", "Communication", 
                   SuspicionLevel.MEDIUM, "+33645678901", "sreyes@encrypted-com.net", 
                   "FR7622222222222222222222222", True, []),
            Person("OPR002", "Viktor Nagy", "Le Transporteur", "Logistique", 
                   SuspicionLevel.MEDIUM, "+33656789012", "vnagy@logistics-pro.com", 
                   "FR7633333333333333333333333", True, []),
        ]
        
        # Innocents (certains avec des connexions suspectes)
        innocents = [
            Person("CIV001", "Marie Dubois", "Comptable", "Employée de banque", 
                   SuspicionLevel.LOW, "+33634567890", "mdubois@banque-nationale.fr", 
                   "FR7644444444444444444444444", False, []),
            Person("CIV002", "Jean-Pierre Martin", "Journaliste", "Reporter", 
                   SuspicionLevel.LOW, "+33623456789", "jpmartin@le-quotidien.fr", 
                   "FR7655555555555555555555555", False, []),
            Person("CIV003", "Anna Schmidt", "Avocate", "Défense pénale", 
                   SuspicionLevel.MEDIUM, "+33612345679", "aschmidt@cabinet-juridique.com", 
                   "FR7666666666666666666666666", False, []),
            Person("CIV004", "Carlos Rodriguez", "Chauffeur", "VTC", 
                   SuspicionLevel.LOW, "+33601234567", "crodriguez@uber-premium.com", 
                   "FR7677777777777777777777777", False, []),
            Person("CIV005", "Natasha Ivanova", "Traductrice", "Freelance", 
                   SuspicionLevel.MEDIUM, "+33690123456", "nivanova@translate-pro.com", 
                   "FR7688888888888888888888888", False, []),
        ]
        
        all_people = criminals + innocents
        
        # Créer les connexions
        connections = [
            ("BOSS001", "LT001"),  # Boss -> Banquière
            ("BOSS001", "LT002"),  # Boss -> Assassin
            ("LT001", "OPR001"),   # Banquière -> Messagère
            ("LT001", "CIV001"),   # Banquière -> Comptable (innocente)
            ("LT002", "OPR002"),   # Assassin -> Transporteur
            ("OPR001", "OPR002"),  # Messagère -> Transporteur
            ("OPR001", "CIV005"),  # Messagère -> Traductrice
            ("OPR002", "CIV004"),  # Transporteur -> Chauffeur
            ("CIV003", "LT002"),   # Avocate -> Assassin (connection suspecte)
            ("CIV002", "OPR001"),  # Journaliste -> Messagère (enquête ?)
        ]
        
        # Ajouter les personnes
        for person in all_people:
            self.people[person.id] = person
            self.graph.add_node(person.id, **person.__dict__)
        
        # Ajouter les connexions
        for person_a, person_b in connections:
            self.people[person_a].connections.append(person_b)
            self.people[person_b].connections.append(person_a)
            self.graph.add_edge(person_a, person_b)
    
    def _generate_activities(self):
        """Génère des activités suspectes et normales"""
        activities = []
        base_date = datetime.now() - timedelta(days=30)
        
        # Activités criminelles
        criminal_activities = [
            # Transactions suspectes
            Activity("TXN001", ActivityType.TRANSACTION, base_date + timedelta(days=1),
                    "BOSS001", "LT001", "Transfert de fonds", 50000, "Banque Suisse"),
            Activity("TXN002", ActivityType.TRANSACTION, base_date + timedelta(days=3),
                    "LT001", "CIV001", "Blanchiment via compte", 25000, "Banque Nationale"),
            Activity("TXN003", ActivityType.TRANSACTION, base_date + timedelta(days=5),
                    "OPR002", "LT001", "Paiement transport", 5000, "Compte offshore"),
            
            # Appels cryptiques
            Activity("CALL001", ActivityType.CALL, base_date + timedelta(days=2),
                    "BOSS001", "LT002", "Le colis est prêt. Procédure Alpha.", 0, "Paris"),
            Activity("CALL002", ActivityType.CALL, base_date + timedelta(days=4),
                    "OPR001", "OPR002", "Livraison à 23h. Point de rendez-vous B.", 0, "Marseille"),
            Activity("CALL003", ActivityType.CALL, base_date + timedelta(days=6),
                    "LT002", "CIV003", "J'ai besoin de vos services. Urgent.", 0, "Nice"),
            
            # Emails chiffrés
            Activity("EMAIL001", ActivityType.EMAIL, base_date + timedelta(days=7),
                    "OPR001", "CIV005", "Traduire ces documents - CONFIDENTIEL", 0, "", True),
            Activity("EMAIL002", ActivityType.EMAIL, base_date + timedelta(days=8),
                    "LT001", "BOSS001", "Opération terminée. Fonds transférés.", 0, "", True),
            
            # Réunions
            Activity("MEET001", ActivityType.MEETING, base_date + timedelta(days=10),
                    "BOSS001", "LT001", "Réunion stratégique", 0, "Restaurant Le Grand Chef"),
            Activity("MEET002", ActivityType.MEETING, base_date + timedelta(days=12),
                    "OPR002", "CIV004", "Transport de matériel", 0, "Entrepôt Zone Industrielle"),
        ]
        
        # Activités normales (leurres)
        normal_activities = [
            Activity("CALL010", ActivityType.CALL, base_date + timedelta(days=1),
                    "CIV002", "CIV001", "Interview pour article sur la banque", 0, "Paris"),
            Activity("EMAIL010", ActivityType.EMAIL, base_date + timedelta(days=2),
                    "CIV003", "CIV002", "Déclaration officielle du cabinet", 0, ""),
            Activity("TXN010", ActivityType.TRANSACTION, base_date + timedelta(days=3),
                    "CIV004", "CIV005", "Paiement course", 45, "Compte personnel"),
        ]
        
        self.activities = criminal_activities + normal_activities
    
    def display_welcome(self):
        """Affiche l'écran d'accueil"""
        print("=" * 80)
        print("🕸️  RÉSEAU DE CONSPIRATION  🕸️")
        print("=" * 80)
        print()
        print("🎯 MISSION: Démanteler un réseau criminel international")
        print("📊 Analysez les données, révélez les connexions, exposez les criminels")
        print()
        print("💡 POINTS D'INVESTIGATION:", self.investigation_points)
        print("🏆 SCORE:", self.game_score)
        print()
    
    def display_menu(self):
        """Affiche le menu principal"""
        print("\n📋 QUE VOULEZ-VOUS FAIRE ?")
        print("1. 📞 Analyser les appels téléphoniques")
        print("2. 📧 Examiner les emails")
        print("3. 💰 Investiguer les transactions")
        print("4. 🤝 Chercher les réunions")
        print("5. 👥 Analyser le réseau de connexions")
        print("6. 🔍 Rechercher une personne spécifique")
        print("7. 🎯 Lancer une accusation")
        print("8. 📊 Voir le tableau de bord")
        print("9. ❓ Aide")
        print("0. 🚪 Quitter")
        print()
    
    def analyze_calls(self):
        """Analyse les appels téléphoniques"""
        if self.investigation_points < 10:
            print("❌ Pas assez de points d'investigation!")
            return
        
        self.investigation_points -= 10
        calls = [a for a in self.activities if a.activity_type == ActivityType.CALL]
        
        print("\n📞 ANALYSE DES APPELS TÉLÉPHONIQUES")
        print("=" * 50)
        
        for call in calls:
            from_person = self.people[call.from_person]
            to_person = self.people[call.to_person]
            
            print(f"📅 {call.timestamp.strftime('%d/%m/%Y %H:%M')}")
            print(f"👤 {from_person.name} ({from_person.alias})")
            print(f"➡️  {to_person.name} ({to_person.alias})")
            print(f"💬 '{call.content}'")
            print(f"📍 {call.location}")
            
            # Révéler la connexion
            connection = tuple(sorted([call.from_person, call.to_person]))
            if connection not in self.discovered_connections:
                self.discovered_connections.add(connection)
                self.game_score += 10
                print("🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+10 points)")
            
            print("-" * 30)
        
        self._check_suspicious_patterns()
    
    def analyze_emails(self):
        """Analyse les emails"""
        if self.investigation_points < 15:
            print("❌ Pas assez de points d'investigation!")
            return
        
        self.investigation_points -= 15
        emails = [a for a in self.activities if a.activity_type == ActivityType.EMAIL]
        
        print("\n📧 ANALYSE DES EMAILS")
        print("=" * 50)
        
        for email in emails:
            from_person = self.people[email.from_person]
            to_person = self.people[email.to_person]
            
            print(f"📅 {email.timestamp.strftime('%d/%m/%Y %H:%M')}")
            print(f"👤 DE: {from_person.name} ({from_person.email})")
            print(f"👤 VERS: {to_person.name} ({to_person.email})")
            
            if email.encrypted:
                print("🔐 EMAIL CHIFFRÉ - Contenu partiellement décodé:")
                print(f"💬 '{email.content[:20]}...'")
                if self.investigation_points >= 20:
                    choice = input("🔓 Décoder complètement? (20 points) [o/n]: ")
                    if choice.lower() == 'o':
                        self.investigation_points -= 20
                        print(f"💬 CONTENU COMPLET: '{email.content}'")
                        self.game_score += 25
            else:
                print(f"💬 '{email.content}'")
            
            connection = tuple(sorted([email.from_person, email.to_person]))
            if connection not in self.discovered_connections:
                self.discovered_connections.add(connection)
                self.game_score += 15
                print("🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+15 points)")
            
            print("-" * 30)
    
    def analyze_transactions(self):
        """Analyse les transactions financières"""
        if self.investigation_points < 20:
            print("❌ Pas assez de points d'investigation!")
            return
        
        self.investigation_points -= 20
        transactions = [a for a in self.activities if a.activity_type == ActivityType.TRANSACTION]
        
        print("\n💰 ANALYSE DES TRANSACTIONS FINANCIÈRES")
        print("=" * 50)
        
        total_suspicious = 0
        
        for txn in transactions:
            from_person = self.people[txn.from_person]
            to_person = self.people[txn.to_person]
            
            print(f"📅 {txn.timestamp.strftime('%d/%m/%Y %H:%M')}")
            print(f"👤 DE: {from_person.name}")
            print(f"👤 VERS: {to_person.name}")
            print(f"💶 MONTANT: {txn.amount:,.2f} €")
            print(f"🏦 LIEU: {txn.location}")
            
            if txn.amount > 10000:
                print("⚠️  TRANSACTION SUSPECTE - Montant élevé!")
                total_suspicious += txn.amount
                self.game_score += 20
            
            if "offshore" in txn.location.lower() or "suisse" in txn.location.lower():
                print("🚨 PARADIS FISCAL DÉTECTÉ!")
                self.game_score += 30
            
            connection = tuple(sorted([txn.from_person, txn.to_person]))
            if connection not in self.discovered_connections:
                self.discovered_connections.add(connection)
                self.game_score += 15
                print("🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+15 points)")
            
            print("-" * 30)
        
        if total_suspicious > 50000:
            print(f"🚨 ALERTE: Montant total suspect de {total_suspicious:,.2f} € détecté!")
            self.game_score += 50
    
    def analyze_meetings(self):
        """Analyse les réunions"""
        if self.investigation_points < 15:
            print("❌ Pas assez de points d'investigation!")
            return
        
        self.investigation_points -= 15
        meetings = [a for a in self.activities if a.activity_type == ActivityType.MEETING]
        
        print("\n🤝 ANALYSE DES RÉUNIONS")
        print("=" * 50)
        
        for meeting in meetings:
            from_person = self.people[meeting.from_person]
            to_person = self.people[meeting.to_person]
            
            print(f"📅 {meeting.timestamp.strftime('%d/%m/%Y %H:%M')}")
            print(f"👤 {from_person.name} & {to_person.name}")
            print(f"💬 SUJET: '{meeting.content}'")
            print(f"📍 LIEU: {meeting.location}")
            
            # Analyse du lieu
            if "restaurant" in meeting.location.lower():
                print("🍽️  Réunion dans un lieu public - Moins suspect")
            elif "entrepôt" in meeting.location.lower():
                print("🏭 Réunion dans un entrepôt - TRÈS SUSPECT!")
                self.game_score += 40
            
            connection = tuple(sorted([meeting.from_person, meeting.to_person]))
            if connection not in self.discovered_connections:
                self.discovered_connections.add(connection)
                self.game_score += 15
                print("🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+15 points)")
            
            print("-" * 30)
    
    def analyze_network(self):
        """Analyse le réseau de connexions"""
        if self.investigation_points < 25:
            print("❌ Pas assez de points d'investigation!")
            return
        
        self.investigation_points -= 25
        
        print("\n👥 ANALYSE DU RÉSEAU DE CONNEXIONS")
        print("=" * 50)
        
        # Calculer la centralité
        centrality = self.graph.betweenness_centrality()
        sorted_centrality = sorted(centrality.items(), key=lambda x: x[1], reverse=True)
        
        print("🎯 PERSONNES LES PLUS CENTRALES (potentiels leaders):")
        for person_id, score in sorted_centrality[:5]:
            person = self.people[person_id]
            print(f"👤 {person.name} ({person.alias}) - Score: {score:.3f}")
            if score > 0.2:
                print("   ⚠️  POSITION TRÈS INFLUENTE!")
                self.game_score += 30
        
        print("\n🔗 CONNEXIONS DÉCOUVERTES:")
        for connection in self.discovered_connections:
            person_a = self.people[connection[0]]
            person_b = self.people[connection[1]]
            print(f"   {person_a.name} ↔ {person_b.name}")
        
        # Recherche de communautés
        try:
            communities = self.graph.find_communities()
            print(f"\n🏘️  COMMUNAUTÉS DÉTECTÉES: {len(communities)}")
            for i, community in enumerate(communities):
                print(f"   Groupe {i+1}: {len(community)} personnes")
                if len(community) >= 3:
                    print("   ⚠️  GROUPE SUSPECT - Forte cohésion!")
                    self.game_score += 20
        except:
            print("\n🏘️  Analyse des communautés impossible (pas assez de données)")
    
    def search_person(self):
        """Recherche d'une personne spécifique"""
        print("\n🔍 RECHERCHE DE PERSONNE")
        print("=" * 50)
        
        print("Personnes connues:")
        for person_id, person in self.people.items():
            print(f"  {person.name} ({person.alias})")
        
        name = input("\n👤 Nom de la personne à rechercher: ")
        
        found_person = None
        for person in self.people.values():
            if name.lower() in person.name.lower() or name.lower() in person.alias.lower():
                found_person = person
                break
        
        if not found_person:
            print("❌ Personne non trouvée!")
            return
        
        if self.investigation_points < 10:
            print("❌ Pas assez de points d'investigation!")
            return
        
        self.investigation_points -= 10
        
        print(f"\n📋 DOSSIER: {found_person.name}")
        print(f"🎭 ALIAS: {found_person.alias}")
        print(f"💼 RÔLE: {found_person.role}")
        print(f"⚠️  NIVEAU DE SUSPICION: {found_person.suspicion_level.name}")
        print(f"📞 TÉLÉPHONE: {found_person.phone}")
        print(f"📧 EMAIL: {found_person.email}")
        print(f"🏦 COMPTE: {found_person.bank_account}")
        
        print(f"\n🔗 CONNEXIONS CONNUES:")
        for connection_id in found_person.connections:
            if connection_id in self.people:
                connected_person = self.people[connection_id]
                connection = tuple(sorted([found_person.id, connection_id]))
                if connection in self.discovered_connections:
                    print(f"   ✅ {connected_person.name} ({connected_person.alias})")
                else:
                    print(f"   ❓ [Connexion non découverte]")
        
        # Activités liées
        person_activities = [a for a in self.activities 
                           if a.from_person == found_person.id or a.to_person == found_person.id]
        
        if person_activities:
            print(f"\n📊 ACTIVITÉS RÉCENTES ({len(person_activities)}):")
            for activity in person_activities[-3:]:  # Dernières 3 activités
                other_person_id = activity.to_person if activity.from_person == found_person.id else activity.from_person
                other_person = self.people[other_person_id]
                print(f"   {activity.activity_type.value.upper()} avec {other_person.name}")
    
    def make_accusation(self):
        """Lancer une accusation"""
        print("\n🎯 LANCER UNE ACCUSATION")
        print("=" * 50)
        
        print("Personnes disponibles:")
        for person_id, person in self.people.items():
            status = "🔴" if person_id in self.exposed_criminals else "⚪"
            print(f"  {status} {person.name} ({person.alias})")
        
        name = input("\n👤 Qui accusez-vous d'être un criminel? ")
        
        accused_person = None
        for person in self.people.values():
            if name.lower() in person.name.lower() or name.lower() in person.alias.lower():
                accused_person = person
                break
        
        if not accused_person:
            print("❌ Personne non trouvée!")
            return
        
        if accused_person.id in self.exposed_criminals:
            print("⚠️  Cette personne a déjà été exposée!")
            return
        
        print(f"\n⚖️  ACCUSATION CONTRE: {accused_person.name}")
        print("Preuves à votre disposition:")
        
        # Compter les preuves
        evidence_score = 0
        
        # Connexions suspectes
        criminal_connections = 0
        for connection_id in accused_person.connections:
            if connection_id in self.people and self.people[connection_id].is_criminal:
                connection = tuple(sorted([accused_person.id, connection_id]))
                if connection in self.discovered_connections:
                    criminal_connections += 1
        
        evidence_score += criminal_connections * 20
        
        # Activités suspectes
        suspicious_activities = 0
        for activity in self.activities:
            if (activity.from_person == accused_person.id or 
                activity.to_person == accused_person.id):
                if (activity.activity_type == ActivityType.TRANSACTION and activity.amount > 10000) or \
                   (activity.encrypted) or \
                   ("offshore" in activity.location.lower()):
                    suspicious_activities += 1
        
        evidence_score += suspicious_activities * 15
        
        print(f"🔗 Connexions criminelles découvertes: {criminal_connections}")
        print(f"🚨 Activités suspectes: {suspicious_activities}")
        print(f"📊 Score de preuves: {evidence_score}")
        
        confirmation = input(f"\n⚖️  Confirmer l'accusation contre {accused_person.name}? [o/n]: ")
        
        if confirmation.lower() != 'o':
            print("❌ Accusation annulée.")
            return
        
        # Révéler le verdict
        print("\n" + "=" * 50)
        if accused_person.is_criminal:
            self.exposed_criminals.add(accused_person.id)
            points_earned = evidence_score + 100
            self.game_score += points_earned
            print(f"✅ SUCCÈS! {accused_person.name} EST UN CRIMINEL!")
            print(f"🏆 +{points_earned} points")
            
            if accused_person.id == "BOSS001":
                print("🎊 FÉLICITATIONS! Vous avez exposé le chef du réseau!")
                self.game_score += 500
        else:
            self.game_score -= 50
            self.investigation_points -= 20
            print(f"❌ ERREUR! {accused_person.name} est innocent!")
            print("🔻 -50 points, -20 points d'investigation")
        
        self._check_victory_condition()
    
    def _check_suspicious_patterns(self):
        """Vérifie les patterns suspects"""
        # Appels nocturnes
        night_calls = [a for a in self.activities 
                      if a.activity_type == ActivityType.CALL and 
                      (a.timestamp.hour < 6 or a.timestamp.hour > 22)]
        
        if len(night_calls) > 2:
            print("🌙 PATTERN DÉTECTÉ: Nombreux appels nocturnes!")
            self.game_score += 25
        
        # Fréquence de communication
        communication_freq = {}
        for activity in self.activities:
            if activity.activity_type in [ActivityType.CALL, ActivityType.EMAIL]:
                pair = tuple(sorted([activity.from_person, activity.to_person]))
                communication_freq[pair] = communication_freq.get(pair, 0) + 1
        
        for pair, freq in communication_freq.items():
            if freq > 3:
                person_a = self.people[pair[0]]
                person_b = self.people[pair[1]]
                print(f"📈 COMMUNICATION FRÉQUENTE: {person_a.name} ↔ {person_b.name} ({freq} fois)")
                self.game_score += 15
    
    def _check_victory_condition(self):
        """Vérifie les conditions de victoire"""
        total_criminals = sum(1 for p in self.people.values() if p.is_criminal)
        exposed_criminals = len(self.exposed_criminals)
        
        print(f"\n📊 PROGRESSION: {exposed_criminals}/{total_criminals} criminels exposés")
        
        if exposed_criminals == total_criminals:
            print("\n" + "🎊" * 20)
            print("🏆 VICTOIRE TOTALE! 🏆")
            print("Vous avez démantelé tout le réseau criminel!")
            print(f"Score final: {self.game_score}")
            print("🎊" * 20)
            return True
        elif exposed_criminals >= total_criminals * 0.8:
            print("🎯 Excellent travail! Le réseau est grandement affaibli!")
        elif exposed_criminals >= total_criminals * 0.5:
            print("👍 Bon progrès! Vous êtes sur la bonne voie!")
        
        return False
    
    def show_dashboard(self):
        """Affiche le tableau de bord"""
        print("\n📊 TABLEAU DE BORD")
        print("=" * 50)
        
        print(f"🏆 Score: {self.game_score}")
        print(f"💡 Points d'investigation: {self.investigation_points}")
        print(f"🔗 Connexions découvertes: {len(self.discovered_connections)}")
        print(f"🎯 Criminels exposés: {len(self.exposed_criminals)}")
        
        total_criminals = sum(1 for p in self.people.values() if p.is_criminal)
        print(f"📈 Progression: {len(self.exposed_criminals)}/{total_criminals} ({len(self.exposed_criminals)/total_criminals*100:.1f}%)")
        
        if self.investigation_points < 20:
            print("⚠️  ATTENTION: Points d'investigation faibles!")
            choice = input("💰 Acheter 50 points pour 100 points de score? [o/n]: ")
            if choice.lower() == 'o' and self.game_score >= 100:
                self.game_score -= 100
                self.investigation_points += 50
                print("✅ Points d'investigation rechargés!")
    
    def show_help(self):
        """Affiche l'aide"""
        print("\n❓ AIDE")
        print("=" * 50)
        print("🎯 OBJECTIF: Exposer tous les criminels du réseau")
        print()
        print("💡 CONSEILS:")
        print("• Analysez différents types de données pour trouver des patterns")
        print("• Les transactions importantes sont souvent suspectes")
        print("• Les emails chiffrés contiennent des informations cruciales")
        print("• Utilisez l'analyse de réseau pour identifier les leaders")
        print("• Accusez seulement quand vous avez des preuves solides")
        print()
        print("⚠️  ATTENTION:")
        print("• Chaque action coûte des points d'investigation")
        print("• Les fausses accusations vous font perdre des points")
        print("• Gérez bien vos ressources!")
    
    def run_game(self):
        """Lance le jeu principal"""
        self.display_welcome()
        
        while True:
            self.display_menu()
            choice = input("🎮 Votre choix: ").strip()
            
            if choice == "1":
                self.analyze_calls()
            elif choice == "2":
                self.analyze_emails()
            elif choice == "3":
                self.analyze_transactions()
            elif choice == "4":
                self.analyze_meetings()
            elif choice == "5":
                self.analyze_network()
            elif choice == "6":
                self.search_person()
            elif choice == "7":
                self.make_accusation()
            elif choice == "8":
                self.show_dashboard()
            elif choice == "9":
                self.show_help()
            elif choice == "0":
                print("\n👋 Merci d'avoir joué à Réseau de Conspiration!")
                print(f"Score final: {self.game_score}")
                break
            else:
                print("❌ Choix invalide!")
            
            # Vérifier la victoire
            if self._check_victory_condition():
                break
            
            # Petite pause pour la lisibilité
            input("\n⏸️  Appuyez sur Entrée pour continuer...")

if __name__ == "__main__":
    try:
        game = ConspiracyNetwork()
        game.run_game()
    except KeyboardInterrupt:
        print("\n\n👋 Jeu interrompu. À bientôt!")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        print("Le jeu s'arrête de manière inattendue.")
