#!/usr/bin/env python3
"""
🕸️ RÉSEAU DE CONSPIRATION - VERSION GRAPHIQUE 🕸️
Jeu d'investigation interactif avec interface graphique
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import random
import json
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Set
from dataclasses import dataclass
from enum import Enum
import threading
import time
from collections import defaultdict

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
    """Graph simple pour l'analyse de réseau"""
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

class ConspiracyNetworkGUI:
    def __init__(self):
        self.people: Dict[str, Person] = {}
        self.activities: List[Activity] = []
        self.graph = SimpleGraph()
        self.discovered_connections: Set[Tuple[str, str]] = set()
        self.exposed_criminals: Set[str] = set()
        self.game_score = 0
        self.investigation_points = 100
        
        # Interface graphique
        self.root = tk.Tk()
        self.setup_gui()
        
        # Générer le réseau criminel
        self._generate_criminal_network()
        self._generate_activities()
        self.update_dashboard()
    
    def setup_gui(self):
        """Configuration de l'interface graphique"""
        self.root.title("🕸️ RÉSEAU DE CONSPIRATION - DÉTECTIVE SIMULATOR")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0a0a0a')
        
        # Centrer la fenêtre
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (1400 // 2)
        y = (self.root.winfo_screenheight() // 2) - (900 // 2)
        self.root.geometry(f"1400x900+{x}+{y}")
        
        # Variables d'animation
        self.animation_colors = ['#ff0040', '#ff4000', '#ff8000', '#ffff00', '#80ff00', '#00ff80', '#00ffff', '#0080ff', '#4000ff', '#8000ff']
        self.current_color_index = 0
        
        # Style ultra-moderne
        style = ttk.Style()
        style.theme_use('clam')
        
        # Styles personnalisés avec couleurs vibrantes
        style.configure('Title.TLabel', font=('Impact', 20, 'bold'), 
                       foreground='#00ffff', background='#0a0a0a')
        style.configure('Score.TLabel', font=('Consolas', 14, 'bold'), 
                       foreground='#00ff00', background='#0a0a0a')
        style.configure('Warning.TLabel', font=('Arial', 12, 'bold'), 
                       foreground='#ff3030', background='#0a0a0a')
        style.configure('Neon.TLabel', font=('Arial', 12, 'bold'), 
                       foreground='#ff00ff', background='#0a0a0a')
        
        # Frame principal avec effet néon
        main_frame = tk.Frame(self.root, bg='#0a0a0a', relief=tk.RAISED, bd=3)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Ajouter des effets d'animation
        self.setup_animations()
        
        # Header avec titre et scores
        self.setup_header(main_frame)
        
        # Frame central avec trois colonnes pour plus d'espace
        content_frame = tk.Frame(main_frame, bg='#0a0a0a')
        content_frame.pack(fill=tk.BOTH, expand=True, pady=15)
        
        # Colonne gauche - Actions (plus large)
        self.setup_left_panel(content_frame)
        
        # Colonne centrale - Visualisations
        self.setup_center_panel(content_frame)
        
        # Colonne droite - Résultats (plus large)
        self.setup_right_panel(content_frame)
    
    def setup_animations(self):
        """Configuration des animations et effets visuels"""
        self.animation_active = True
        self.pulse_direction = 1
        self.pulse_alpha = 0.5
        
        # Démarrer l'animation du titre
        self.animate_title()
        
        # Démarrer les effets de particules
        self.create_particle_effects()
    
    def animate_title(self):
        """Animation du titre avec effet néon pulsant"""
        if hasattr(self, 'title_label') and self.animation_active:
            # Changer la couleur du titre
            colors = ['#00ffff', '#ff00ff', '#ffff00', '#00ff00', '#ff0080', '#8000ff']
            color = colors[self.current_color_index % len(colors)]
            self.title_label.configure(foreground=color)
            
            self.current_color_index += 1
            
            # Programmer la prochaine animation
            self.root.after(500, self.animate_title)
    
    def create_particle_effects(self):
        """Créer des effets de particules en arrière-plan"""
        # Cette fonction pourrait créer des éléments Canvas avec des points animés
        # Pour simplifier, on va utiliser des labels colorés qui bougent
        pass
    
    def setup_header(self, parent):
        """Configuration du header avec effets néon"""
        header_frame = tk.Frame(parent, bg='#0a0a0a', relief=tk.RIDGE, bd=2)
        header_frame.pack(fill=tk.X, pady=(0, 25))
        
        # Titre principal avec effet d'ombre néon
        title_container = tk.Frame(header_frame, bg='#0a0a0a')
        title_container.pack(pady=15)
        
        # Titre avec effet de relief
        self.title_label = tk.Label(title_container, 
                                   text="🕸️ RÉSEAU DE CONSPIRATION 🕸️", 
                                   font=('Impact', 24, 'bold'),
                                   fg='#00ffff', bg='#0a0a0a',
                                   relief=tk.RAISED, bd=3)
        self.title_label.pack()
        
        # Sous-titre animé
        subtitle = tk.Label(title_container,
                           text="🔥 DÉTECTIVE CYBER SIMULATOR 2025 🔥",
                           font=('Courier New', 14, 'bold'),
                           fg='#ff3030', bg='#0a0a0a')
        subtitle.pack(pady=5)
        
        # Frame des scores avec bordures néon
        score_container = tk.Frame(header_frame, bg='#0a0a0a', relief=tk.GROOVE, bd=3)
        score_container.pack(fill=tk.X, padx=20, pady=10)
        
        score_frame = tk.Frame(score_container, bg='#111111')
        score_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Scores avec couleurs vives et icônes
        self.score_label = tk.Label(score_frame, 
                                   text="🏆 SCORE: 0", 
                                   font=('Consolas', 16, 'bold'),
                                   fg='#ffff00', bg='#111111',
                                   relief=tk.RAISED, bd=2)
        self.score_label.pack(side=tk.LEFT, padx=15)
        
        self.points_label = tk.Label(score_frame, 
                                    text="💡 POINTS: 100", 
                                    font=('Consolas', 16, 'bold'),
                                    fg='#00ff00', bg='#111111',
                                    relief=tk.RAISED, bd=2)
        self.points_label.pack(side=tk.LEFT, padx=15)
        
        self.progress_label = tk.Label(score_frame, 
                                      text="🎯 CRIMINELS: 0/5", 
                                      font=('Consolas', 16, 'bold'),
                                      fg='#ff00ff', bg='#111111',
                                      relief=tk.RAISED, bd=2)
        self.progress_label.pack(side=tk.LEFT, padx=15)
        
        # Barre de progression avec couleurs dynamiques
        progress_container = tk.Frame(score_frame, bg='#111111')
        progress_container.pack(side=tk.RIGHT, padx=20)
        
        tk.Label(progress_container, text="PROGRESSION:", 
                font=('Arial', 10, 'bold'), fg='#ffffff', bg='#111111').pack()
        
        self.progress_bar = ttk.Progressbar(progress_container, 
                                           length=250, height=20, 
                                           mode='determinate')
        self.progress_bar.pack(pady=5)
    
    def setup_left_panel(self, parent):
        """Configuration du panneau gauche (actions) avec style cyberpunk"""
        left_frame = tk.LabelFrame(parent, text="🎮 CONSOLE D'INVESTIGATION CYBER", 
                                 bg='#0a0a0a', fg='#00ffff', 
                                 font=('Courier New', 14, 'bold'),
                                 relief=tk.RIDGE, bd=3)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))
        
        # Boutons d'action avec animations et effets
        actions = [
            ("📞 ANALYSER APPELS", self.analyze_calls, "#ff0040", "Intercepter communications"),
            ("📧 SCANNER EMAILS", self.analyze_emails, "#4000ff", "Décrypter correspondances"),
            ("💰 TRACER FONDS", self.analyze_transactions, "#ff8000", "Suivre l'argent sale"),
            ("🤝 SURVEILLER RENCONTRES", self.analyze_meetings, "#8000ff", "Espionner réunions"),
            ("🕸️ MAPPER RÉSEAU", self.analyze_network, "#ff00ff", "Analyser connexions"),
            ("🔍 PROFILER SUSPECT", self.search_person, "#00ff80", "Dossier personnel"),
            ("🎯 LANCER ACCUSATION", self.make_accusation, "#ff3030", "Arrêter criminel"),
        ]
        
        # Container pour les boutons avec espacement
        button_container = tk.Frame(left_frame, bg='#0a0a0a')
        button_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.action_buttons = []
        for i, (text, command, color, desc) in enumerate(actions):
            # Frame pour chaque bouton avec description
            btn_frame = tk.Frame(button_container, bg='#0a0a0a', relief=tk.GROOVE, bd=2)
            btn_frame.pack(fill=tk.X, pady=8)
            
            # Bouton principal avec effet 3D
            btn = tk.Button(btn_frame, text=text, command=command,
                          bg=color, fg='white', 
                          font=('Consolas', 12, 'bold'),
                          relief=tk.RAISED, bd=4, pady=12,
                          activebackground=self.lighten_color(color),
                          activeforeground='#ffffff',
                          cursor='hand2')
            btn.pack(fill=tk.X, padx=5, pady=3)
            
            # Description du bouton
            desc_label = tk.Label(btn_frame, text=f"→ {desc}",
                                 font=('Arial', 9, 'italic'),
                                 fg='#cccccc', bg='#0a0a0a')
            desc_label.pack(pady=2)
            
            # Effet hover
            btn.bind("<Enter>", lambda e, b=btn, c=color: self.on_button_hover(b, c))
            btn.bind("<Leave>", lambda e, b=btn, c=color: self.on_button_leave(b, c))
            
            self.action_buttons.append(btn)
        
        # Indicateur de statut en bas
        self.setup_status_indicator(left_frame)
    
    def setup_people_panel(self, parent):
        """Configuration du panneau des personnes avec style cyberpunk"""
        people_frame = tk.LabelFrame(parent, text="👥 BASE DE DONNÉES SUSPECTS", 
                                   bg='#0a0a0a', fg='#ff00ff', 
                                   font=('Courier New', 12, 'bold'),
                                   relief=tk.RIDGE, bd=2)
        people_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Container avec scrollbar
        container = tk.Frame(people_frame, bg='#0a0a0a')
        container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Liste scrollable des personnes avec couleurs
        self.people_listbox = tk.Listbox(container, 
                                       bg='#111111', fg='#00ffff',
                                       selectbackground='#ff00ff', 
                                       selectforeground='#ffffff',
                                       font=('Consolas', 10, 'bold'),
                                       relief=tk.SUNKEN, bd=3)
        
        scrollbar = tk.Scrollbar(container, orient=tk.VERTICAL, 
                               bg='#333333', troughcolor='#111111')
        self.people_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.people_listbox.yview)
        
        self.people_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind double-click pour voir les détails
        self.people_listbox.bind('<Double-1>', self.show_person_details)
        
        # Instructions avec style
        instructions = tk.Label(people_frame, 
                              text="🖱️ Double-clic pour analyser un suspect",
                              font=('Arial', 9, 'italic'),
                              fg='#cccccc', bg='#0a0a0a')
        instructions.pack(pady=5)
    
    def setup_right_panel(self, parent):
        """Configuration du panneau droit (résultats) avec style matrix"""
        right_frame = tk.LabelFrame(parent, text="� TERMINAL D'INVESTIGATION", 
                                  bg='#0a0a0a', fg='#00ff00', 
                                  font=('Courier New', 14, 'bold'),
                                  relief=tk.RIDGE, bd=3)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Header du terminal
        terminal_header = tk.Frame(right_frame, bg='#000000', relief=tk.RAISED, bd=2)
        terminal_header.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(terminal_header, text="🖥️ DETECTIVE TERMINAL v2.0",
                font=('Courier New', 12, 'bold'),
                fg='#00ff00', bg='#000000').pack(pady=5)
        
        # Zone de texte pour les résultats avec style terminal
        self.results_text = scrolledtext.ScrolledText(right_frame, 
                                                    bg='#000000', fg='#00ff00',
                                                    font=('Courier New', 11), 
                                                    wrap=tk.WORD,
                                                    relief=tk.SUNKEN, bd=3,
                                                    insertbackground='#00ff00')
        self.results_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Configurer les tags pour les couleurs avec style cyberpunk
        self.results_text.tag_configure("success", foreground="#00ff00", font=('Courier New', 11, 'bold'))
        self.results_text.tag_configure("warning", foreground="#ffff00", font=('Courier New', 11, 'bold'))
        self.results_text.tag_configure("error", foreground="#ff0040", font=('Courier New', 11, 'bold'))
        self.results_text.tag_configure("info", foreground="#00ffff", font=('Courier New', 11))
        self.results_text.tag_configure("title", foreground="#ff00ff", font=('Courier New', 14, 'bold'))
        self.results_text.tag_configure("highlight", foreground="#ffffff", background="#ff0040")
        
        # Curseur clignotant simulé
        self.add_terminal_cursor()
        
        # Message de bienvenue avec style Matrix
        welcome_msg = """
┌─────────────────────────────────────────────────────────┐
│ 🕸️  RÉSEAU DE CONSPIRATION - TERMINAL ACTIVÉ  🕸️        │
│                                                         │
│ ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ │
│ ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗│
│    ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║│
│    ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║│
│    ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║│
│    ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝│
└─────────────────────────────────────────────────────────┘

🎯 MISSION: Démanteler réseau criminel international
📊 STATUT: Systèmes opérationnels
� ACCÈS: Détective autorisé

⚡ INSTRUCTIONS CYBER:
• Utilisez les modules d'investigation à gauche
• Analysez les patterns de données suspectes  
• Gérez vos points d'investigation stratégiquement
• Accusez seulement avec preuves solides

⚠️  ALERTE: Fausses accusations = pénalités!

>>> Initialisation des systèmes terminée <<<
>>> Commencez votre investigation...

"""
        self.add_result(welcome_msg, "info")
    
    def add_result(self, text, tag="normal"):
        """Ajouter du texte dans la zone de résultats avec effets"""
        # Ajouter timestamp cyber
        from datetime import datetime
        timestamp = datetime.now().strftime("[%H:%M:%S]")
        
        # Formatage spécial selon le tag
        if tag == "success":
            formatted_text = f"\n{timestamp} ✅ SUCCESS: {text}"
        elif tag == "error":
            formatted_text = f"\n{timestamp} ❌ ERROR: {text}"
        elif tag == "warning":
            formatted_text = f"\n{timestamp} ⚠️ WARNING: {text}"
        elif tag == "title":
            formatted_text = f"\n{timestamp} 🎯 {text}"
        else:
            formatted_text = f"\n{timestamp} ℹ️ {text}"
        
        self.results_text.insert(tk.END, formatted_text + "\n", tag)
        self.results_text.see(tk.END)
        
        # Effet sonore simulé (flash de couleur)
        if tag in ["success", "error", "warning"]:
            self.flash_result_area(tag)
    
    def flash_result_area(self, tag):
        """Effet de flash pour les résultats importants"""
        original_bg = self.results_text.cget('bg')
        flash_colors = {
            "success": "#004400",
            "error": "#440000", 
            "warning": "#444400"
        }
        
        flash_color = flash_colors.get(tag, original_bg)
        
        # Flash rapide
        self.results_text.configure(bg=flash_color)
        self.root.after(150, lambda: self.results_text.configure(bg=original_bg))
    
    def update_dashboard(self):
        """Mettre à jour le tableau de bord avec effets visuels"""
        # Mise à jour des labels avec animations
        self.score_label.config(text=f"🏆 SCORE: {self.game_score:,}")
        self.points_label.config(text=f"💡 POINTS: {self.investigation_points}")
        
        total_criminals = sum(1 for p in self.people.values() if p.is_criminal)
        exposed = len(self.exposed_criminals)
        self.progress_label.config(text=f"🎯 CRIMINELS: {exposed}/{total_criminals}")
        
        # Animation de la barre de progression
        progress_percent = (exposed / total_criminals) * 100 if total_criminals > 0 else 0
        self.animate_progress_bar(progress_percent)
        
        # Mise à jour de la liste des personnes avec couleurs
        self.update_people_list()
        
        # Mise à jour de la visualisation réseau
        self.update_network_visualization()
        
        # Mise à jour du statut
        if self.investigation_points < 20:
            self.status_label.config(text="🟡 RESSOURCES FAIBLES", fg="#ffff00")
        elif exposed == total_criminals:
            self.status_label.config(text="🟢 MISSION ACCOMPLIE", fg="#00ff00")
        else:
            self.status_label.config(text="🟢 OPÉRATIONNEL", fg="#00ff00")
        
        # Vérifier la victoire avec effet spécial
        if exposed == total_criminals and total_criminals > 0:
            self.trigger_victory_effects()
    
    def animate_progress_bar(self, target_value):
        """Animer la barre de progression"""
        current_value = self.progress_bar['value']
        if current_value < target_value:
            step = min(5, target_value - current_value)
            self.progress_bar['value'] = current_value + step
            self.root.after(50, lambda: self.animate_progress_bar(target_value))
        else:
            self.progress_bar['value'] = target_value
    
    def update_people_list(self):
        """Mettre à jour la liste des personnes avec style cyberpunk"""
        self.people_listbox.delete(0, tk.END)
        
        for person_id, person in self.people.items():
            # Statut avec couleurs vives
            if person_id in self.exposed_criminals:
                status = "🔴 ARRÊTÉ"
                suspicion = ""
            else:
                status = "⚪ LIBRE"
                suspicion_icons = {
                    SuspicionLevel.CRITICAL: "🚨 CRITIQUE",
                    SuspicionLevel.HIGH: "⚠️ ÉLEVÉ", 
                    SuspicionLevel.MEDIUM: "❓ MOYEN",
                    SuspicionLevel.LOW: "✅ FAIBLE"
                }
                suspicion = suspicion_icons.get(person.suspicion_level, "❓")
            
            # Formatage avec style terminal
            display_text = f"{status} │ {suspicion} │ {person.name.upper()}"
            if person.alias != person.name:
                display_text += f" ({person.alias.upper()})"
            
            self.people_listbox.insert(tk.END, display_text)
            
            # Colorer selon le statut
            if person_id in self.exposed_criminals:
                self.people_listbox.itemconfig(tk.END, {'fg': '#ff4040'})
            elif person.suspicion_level == SuspicionLevel.CRITICAL:
                self.people_listbox.itemconfig(tk.END, {'fg': '#ff8040'})
            elif person.suspicion_level == SuspicionLevel.HIGH:
                self.people_listbox.itemconfig(tk.END, {'fg': '#ffff40'})
            else:
                self.people_listbox.itemconfig(tk.END, {'fg': '#40ff40'})
    
    def show_person_details(self, event):
        """Afficher les détails d'une personne"""
        selection = self.people_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        person_id = list(self.people.keys())[index]
        person = self.people[person_id]
        
        details = f"""
📋 DOSSIER: {person.name}
🎭 ALIAS: {person.alias}
💼 RÔLE: {person.role}
⚠️ SUSPICION: {person.suspicion_level.name}
📞 TÉLÉPHONE: {person.phone}
📧 EMAIL: {person.email}
🏦 COMPTE: {person.bank_account}

🔗 CONNEXIONS:"""
        
        for connection_id in person.connections:
            if connection_id in self.people:
                connected = self.people[connection_id]
                connection = tuple(sorted([person_id, connection_id]))
                status = "✅" if connection in self.discovered_connections else "❓"
                details += f"\n   {status} {connected.name}"
        
        self.add_result(details, "info")
    
    def check_cost(self, cost):
        """Vérifier si on a assez de points"""
        if self.investigation_points < cost:
            messagebox.showerror("Points insuffisants", 
                               f"Cette action coûte {cost} points.\nVous n'avez que {self.investigation_points} points!")
            return False
        return True
    
    def analyze_calls(self):
        """Analyser les appels téléphoniques"""
        if not self.check_cost(10):
            return
        
        self.investigation_points -= 10
        calls = [a for a in self.activities if a.activity_type == ActivityType.CALL]
        
        result = "📞 ANALYSE DES APPELS TÉLÉPHONIQUES\n" + "="*50 + "\n"
        
        for call in calls:
            from_person = self.people[call.from_person]
            to_person = self.people[call.to_person]
            
            result += f"📅 {call.timestamp.strftime('%d/%m/%Y %H:%M')}\n"
            result += f"👤 {from_person.name} ({from_person.alias})\n"
            result += f"➡️  {to_person.name} ({to_person.alias})\n"
            result += f"💬 '{call.content}'\n"
            result += f"📍 {call.location}\n"
            
            # Révéler la connexion
            connection = tuple(sorted([call.from_person, call.to_person]))
            if connection not in self.discovered_connections:
                self.discovered_connections.add(connection)
                self.game_score += 10
                result += "🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+10 points)\n"
            
            result += "-" * 30 + "\n"
        
        self._check_suspicious_patterns()
        self.add_result(result, "success")
        self.update_dashboard()
    
    def analyze_emails(self):
        """Analyser les emails"""
        if not self.check_cost(15):
            return
        
        self.investigation_points -= 15
        emails = [a for a in self.activities if a.activity_type == ActivityType.EMAIL]
        
        result = "📧 ANALYSE DES EMAILS\n" + "="*50 + "\n"
        
        for email in emails:
            from_person = self.people[email.from_person]
            to_person = self.people[email.to_person]
            
            result += f"📅 {email.timestamp.strftime('%d/%m/%Y %H:%M')}\n"
            result += f"👤 DE: {from_person.name} ({from_person.email})\n"
            result += f"👤 VERS: {to_person.name} ({to_person.email})\n"
            
            if email.encrypted:
                result += "🔐 EMAIL CHIFFRÉ - Contenu partiellement décodé:\n"
                result += f"💬 '{email.content[:20]}...'\n"
                
                if self.investigation_points >= 20:
                    decode = messagebox.askyesno("Décodage", 
                                               f"Décoder complètement cet email?\nCoût: 20 points")
                    if decode:
                        self.investigation_points -= 20
                        result += f"💬 CONTENU COMPLET: '{email.content}'\n"
                        self.game_score += 25
                        result += "🔓 Email décodé avec succès! (+25 points)\n"
            else:
                result += f"💬 '{email.content}'\n"
            
            connection = tuple(sorted([email.from_person, email.to_person]))
            if connection not in self.discovered_connections:
                self.discovered_connections.add(connection)
                self.game_score += 15
                result += "🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+15 points)\n"
            
            result += "-" * 30 + "\n"
        
        self.add_result(result, "success")
        self.update_dashboard()
    
    def analyze_transactions(self):
        """Analyser les transactions"""
        if not self.check_cost(20):
            return
        
        self.investigation_points -= 20
        transactions = [a for a in self.activities if a.activity_type == ActivityType.TRANSACTION]
        
        result = "💰 ANALYSE DES TRANSACTIONS FINANCIÈRES\n" + "="*50 + "\n"
        total_suspicious = 0
        
        for txn in transactions:
            from_person = self.people[txn.from_person]
            to_person = self.people[txn.to_person]
            
            result += f"📅 {txn.timestamp.strftime('%d/%m/%Y %H:%M')}\n"
            result += f"👤 DE: {from_person.name}\n"
            result += f"👤 VERS: {to_person.name}\n"
            result += f"💶 MONTANT: {txn.amount:,.2f} €\n"
            result += f"🏦 LIEU: {txn.location}\n"
            
            if txn.amount > 10000:
                result += "⚠️ TRANSACTION SUSPECTE - Montant élevé!\n"
                total_suspicious += txn.amount
                self.game_score += 20
            
            if "offshore" in txn.location.lower() or "suisse" in txn.location.lower():
                result += "🚨 PARADIS FISCAL DÉTECTÉ!\n"
                self.game_score += 30
            
            connection = tuple(sorted([txn.from_person, txn.to_person]))
            if connection not in self.discovered_connections:
                self.discovered_connections.add(connection)
                self.game_score += 15
                result += "🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+15 points)\n"
            
            result += "-" * 30 + "\n"
        
        if total_suspicious > 50000:
            result += f"🚨 ALERTE: Montant total suspect de {total_suspicious:,.2f} € détecté!\n"
            self.game_score += 50
        
        self.add_result(result, "warning")
        self.update_dashboard()
    
    def analyze_meetings(self):
        """Analyser les réunions"""
        if not self.check_cost(15):
            return
        
        self.investigation_points -= 15
        meetings = [a for a in self.activities if a.activity_type == ActivityType.MEETING]
        
        result = "🤝 ANALYSE DES RÉUNIONS\n" + "="*50 + "\n"
        
        for meeting in meetings:
            from_person = self.people[meeting.from_person]
            to_person = self.people[meeting.to_person]
            
            result += f"📅 {meeting.timestamp.strftime('%d/%m/%Y %H:%M')}\n"
            result += f"👤 {from_person.name} & {to_person.name}\n"
            result += f"💬 SUJET: '{meeting.content}'\n"
            result += f"📍 LIEU: {meeting.location}\n"
            
            if "restaurant" in meeting.location.lower():
                result += "🍽️ Réunion dans un lieu public - Moins suspect\n"
            elif "entrepôt" in meeting.location.lower():
                result += "🏭 Réunion dans un entrepôt - TRÈS SUSPECT!\n"
                self.game_score += 40
            
            connection = tuple(sorted([meeting.from_person, meeting.to_person]))
            if connection not in self.discovered_connections:
                self.discovered_connections.add(connection)
                self.game_score += 15
                result += "🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+15 points)\n"
            
            result += "-" * 30 + "\n"
        
        self.add_result(result, "info")
        self.update_dashboard()
    
    def analyze_network(self):
        """Analyser le réseau de connexions"""
        if not self.check_cost(25):
            return
        
        self.investigation_points -= 25
        
        result = "🕸️ ANALYSE DU RÉSEAU DE CONNEXIONS\n" + "="*50 + "\n"
        
        # Calculer la centralité
        centrality = self.graph.betweenness_centrality()
        sorted_centrality = sorted(centrality.items(), key=lambda x: x[1], reverse=True)
        
        result += "🎯 PERSONNES LES PLUS CENTRALES (potentiels leaders):\n"
        for person_id, score in sorted_centrality[:5]:
            person = self.people[person_id]
            result += f"👤 {person.name} ({person.alias}) - Score: {score:.3f}\n"
            if score > 0.2:
                result += "   ⚠️ POSITION TRÈS INFLUENTE!\n"
                self.game_score += 30
        
        result += "\n🔗 CONNEXIONS DÉCOUVERTES:\n"
        for connection in self.discovered_connections:
            person_a = self.people[connection[0]]
            person_b = self.people[connection[1]]
            result += f"   {person_a.name} ↔ {person_b.name}\n"
        
        # Analyse des communautés
        try:
            communities = self.graph.find_communities()
            result += f"\n🏘️ COMMUNAUTÉS DÉTECTÉES: {len(communities)}\n"
            for i, community in enumerate(communities):
                result += f"   Groupe {i+1}: {len(community)} personnes\n"
                if len(community) >= 3:
                    result += "   ⚠️ GROUPE SUSPECT - Forte cohésion!\n"
                    self.game_score += 20
        except:
            result += "\n🏘️ Analyse des communautés impossible (pas assez de données)\n"
        
        self.add_result(result, "title")
        self.update_dashboard()
    
    def search_person(self):
        """Rechercher une personne spécifique"""
        # Dialog pour choisir une personne
        names = [f"{p.name} ({p.alias})" for p in self.people.values()]
        
        # Fenêtre de sélection
        search_window = tk.Toplevel(self.root)
        search_window.title("🔍 Recherche de Personne")
        search_window.geometry("400x300")
        search_window.configure(bg='#1a1a2e')
        
        tk.Label(search_window, text="Sélectionnez une personne:", 
                bg='#1a1a2e', fg='#ffffff', font=('Arial', 12)).pack(pady=10)
        
        listbox = tk.Listbox(search_window, bg='#2d3436', fg='#ffffff', font=('Arial', 10))
        for name in names:
            listbox.insert(tk.END, name)
        listbox.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        def on_select():
            selection = listbox.curselection()
            if selection and self.check_cost(10):
                index = selection[0]
                person_id = list(self.people.keys())[index]
                self.investigation_points -= 10
                self.show_person_details(None)  # Trigger person details
                search_window.destroy()
        
        tk.Button(search_window, text="Rechercher (10 points)", command=on_select,
                 bg='#00b894', fg='white', font=('Arial', 10, 'bold')).pack(pady=10)
    
    def make_accusation(self):
        """Lancer une accusation"""
        # Fenêtre d'accusation
        acc_window = tk.Toplevel(self.root)
        acc_window.title("🎯 Lancer une Accusation")
        acc_window.geometry("500x400")
        acc_window.configure(bg='#1a1a2e')
        
        tk.Label(acc_window, text="🎯 QUI ACCUSEZ-VOUS D'ÊTRE UN CRIMINEL?", 
                bg='#1a1a2e', fg='#ffffff', font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Liste des personnes non encore exposées
        available_people = [(id, p) for id, p in self.people.items() if id not in self.exposed_criminals]
        
        listbox = tk.Listbox(acc_window, bg='#2d3436', fg='#ffffff', font=('Arial', 10))
        for person_id, person in available_people:
            status = "🔴" if person.is_criminal else "⚪"
            listbox.insert(tk.END, f"{status} {person.name} ({person.alias})")
        listbox.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        def confirm_accusation():
            selection = listbox.curselection()
            if not selection:
                messagebox.showwarning("Sélection", "Veuillez sélectionner une personne!")
                return
            
            index = selection[0]
            person_id, accused_person = available_people[index]
            
            # Calculer les preuves
            evidence_score = self._calculate_evidence(accused_person)
            
            # Confirmation
            confirm = messagebox.askyesno("Confirmation", 
                f"Accuser {accused_person.name} d'être un criminel?\n\n"
                f"Score de preuves: {evidence_score}\n"
                f"Cette décision est irréversible!")
            
            if confirm:
                self._process_accusation(person_id, accused_person, evidence_score)
                acc_window.destroy()
        
        tk.Button(acc_window, text="🎯 CONFIRMER L'ACCUSATION", command=confirm_accusation,
                 bg='#e17055', fg='white', font=('Arial', 12, 'bold')).pack(pady=20)
    
    def _calculate_evidence(self, accused_person):
        """Calculer le score de preuves"""
        evidence_score = 0
        
        # Connexions criminelles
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
        
        return evidence_score
    
    def _process_accusation(self, person_id, accused_person, evidence_score):
        """Traiter une accusation"""
        if accused_person.is_criminal:
            self.exposed_criminals.add(person_id)
            points_earned = evidence_score + 100
            self.game_score += points_earned
            
            result = f"✅ SUCCÈS! {accused_person.name} EST UN CRIMINEL!\n"
            result += f"🏆 +{points_earned} points\n"
            
            if person_id == "BOSS001":
                result += "🎊 FÉLICITATIONS! Vous avez exposé le chef du réseau!\n"
                self.game_score += 500
            
            self.add_result(result, "success")
        else:
            self.game_score -= 50
            self.investigation_points -= 20
            
            result = f"❌ ERREUR! {accused_person.name} est innocent!\n"
            result += "🔻 -50 points, -20 points d'investigation\n"
            
            self.add_result(result, "error")
        
        self.update_dashboard()
    
    def show_victory(self):
        """Afficher l'écran de victoire"""
        victory_window = tk.Toplevel(self.root)
        victory_window.title("🏆 VICTOIRE!")
        victory_window.geometry("600x400")
        victory_window.configure(bg='#1a1a2e')
        
        # Message de victoire avec animation
        victory_text = """
🎊🎊🎊 VICTOIRE TOTALE! 🎊🎊🎊

🕵️‍♂️ FÉLICITATIONS DÉTECTIVE! 🕵️‍♀️

Vous avez réussi à démanteler tout le réseau criminel!
Vos compétences d'investigation sont exceptionnelles!

🏆 SCORE FINAL: """ + str(self.game_score) + """

🎯 TOUS LES CRIMINELS ONT ÉTÉ EXPOSÉS!

Voulez-vous rejouer pour améliorer votre score?
"""
        
        label = tk.Label(victory_window, text=victory_text, 
                        bg='#1a1a2e', fg='#00ff88', 
                        font=('Arial', 14, 'bold'), justify=tk.CENTER)
        label.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
        
        def restart_game():
            victory_window.destroy()
            self.restart_game()
        
        def quit_game():
            self.root.quit()
        
        button_frame = tk.Frame(victory_window, bg='#1a1a2e')
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="🔄 REJOUER", command=restart_game,
                 bg='#00b894', fg='white', font=('Arial', 12, 'bold')).pack(side=tk.LEFT, padx=10)
        
        tk.Button(button_frame, text="🚪 QUITTER", command=quit_game,
                 bg='#e17055', fg='white', font=('Arial', 12, 'bold')).pack(side=tk.LEFT, padx=10)
    
    def restart_game(self):
        """Redémarrer le jeu"""
        # Réinitialiser toutes les variables
        self.people.clear()
        self.activities.clear()
        self.graph = SimpleGraph()
        self.discovered_connections.clear()
        self.exposed_criminals.clear()
        self.game_score = 0
        self.investigation_points = 100
        
        # Regénérer le contenu
        self._generate_criminal_network()
        self._generate_activities()
        
        # Nettoyer l'interface
        self.results_text.delete(1.0, tk.END)
        welcome_msg = """🔄 NOUVELLE PARTIE COMMENCÉE!

Bonne chance dans votre nouvelle investigation!
"""
        self.add_result(welcome_msg, "success")
        
        self.update_dashboard()
    
    def _generate_criminal_network(self):
        """Génère un réseau criminel complexe"""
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
        
        # Innocents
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
        
        # Connexions
        connections = [
            ("BOSS001", "LT001"), ("BOSS001", "LT002"), ("LT001", "OPR001"),
            ("LT001", "CIV001"), ("LT002", "OPR002"), ("OPR001", "OPR002"),
            ("OPR001", "CIV005"), ("OPR002", "CIV004"), ("CIV003", "LT002"),
            ("CIV002", "OPR001"),
        ]
        
        # Ajouter les personnes et connexions
        for person in all_people:
            self.people[person.id] = person
            self.graph.add_node(person.id, **person.__dict__)
        
        for person_a, person_b in connections:
            self.people[person_a].connections.append(person_b)
            self.people[person_b].connections.append(person_a)
            self.graph.add_edge(person_a, person_b)
    
    def _generate_activities(self):
        """Génère des activités suspectes et normales"""
        base_date = datetime.now() - timedelta(days=30)
        
        # Activités criminelles et normales
        criminal_activities = [
            Activity("TXN001", ActivityType.TRANSACTION, base_date + timedelta(days=1),
                    "BOSS001", "LT001", "Transfert de fonds", 50000, "Banque Suisse"),
            Activity("CALL001", ActivityType.CALL, base_date + timedelta(days=2),
                    "BOSS001", "LT002", "Le colis est prêt. Procédure Alpha.", 0, "Paris"),
            Activity("EMAIL001", ActivityType.EMAIL, base_date + timedelta(days=7),
                    "OPR001", "CIV005", "Traduire ces documents - CONFIDENTIEL", 0, "", True),
            Activity("MEET001", ActivityType.MEETING, base_date + timedelta(days=10),
                    "BOSS001", "LT001", "Réunion stratégique", 0, "Restaurant Le Grand Chef"),
        ]
        
        normal_activities = [
            Activity("CALL010", ActivityType.CALL, base_date + timedelta(days=1),
                    "CIV002", "CIV001", "Interview pour article sur la banque", 0, "Paris"),
            Activity("TXN010", ActivityType.TRANSACTION, base_date + timedelta(days=3),
                    "CIV004", "CIV005", "Paiement course", 45, "Compte personnel"),
        ]
        
        self.activities = criminal_activities + normal_activities
    
    def _check_suspicious_patterns(self):
        """Vérifier les patterns suspects"""
        # Appels nocturnes
        night_calls = [a for a in self.activities 
                      if a.activity_type == ActivityType.CALL and 
                      (a.timestamp.hour < 6 or a.timestamp.hour > 22)]
        
        if len(night_calls) > 2:
            self.add_result("🌙 PATTERN DÉTECTÉ: Nombreux appels nocturnes!", "warning")
            self.game_score += 25
    
    def run(self):
        """Lancer le jeu"""
        self.root.mainloop()

    def lighten_color(self, color):
        """Éclaircir une couleur pour l'effet hover"""
        color_map = {
            "#ff0040": "#ff4070",
            "#4000ff": "#7040ff",
            "#ff8000": "#ffaa40",
            "#8000ff": "#a040ff",
            "#ff00ff": "#ff40ff",
            "#00ff80": "#40ffaa",
            "#ff3030": "#ff6060"
        }
        return color_map.get(color, "#ffffff")
    
    def on_button_hover(self, button, color):
        """Effet au survol du bouton"""
        button.configure(bg=self.lighten_color(color), relief=tk.RAISED, bd=6)
    
    def on_button_leave(self, button, color):
        """Effet à la sortie du survol"""
        button.configure(bg=color, relief=tk.RAISED, bd=4)
    
    def setup_status_indicator(self, parent):
        """Indicateur de statut avec LED"""
        status_frame = tk.Frame(parent, bg='#0a0a0a', relief=tk.SUNKEN, bd=2)
        status_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(status_frame, text="🔴 STATUT SYSTÈME:", 
                font=('Courier New', 10, 'bold'), 
                fg='#ff0000', bg='#0a0a0a').pack(pady=5)
        
        self.status_label = tk.Label(status_frame, text="🟢 OPÉRATIONNEL",
                                    font=('Courier New', 12, 'bold'),
                                    fg='#00ff00', bg='#0a0a0a')
        self.status_label.pack(pady=5)
    
    def setup_center_panel(self, parent):
        """Configuration du panneau central (visualisations)"""
        center_frame = tk.LabelFrame(parent, text="📊 CENTRE DE VISUALISATION", 
                                   bg='#0a0a0a', fg='#ffff00', 
                                   font=('Courier New', 14, 'bold'),
                                   relief=tk.RIDGE, bd=3)
        center_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)
        
        # Canvas pour les graphiques
        self.viz_canvas = tk.Canvas(center_frame, bg='#000000', 
                                   relief=tk.SUNKEN, bd=3,
                                   highlightbackground='#00ffff')
        self.viz_canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Dessiner un graphique de réseau initial
        self.draw_network_visualization()
        
        # Frame pour les personnes avec style amélioré
        self.setup_people_panel(center_frame)
    
    def add_terminal_cursor(self):
        """Ajouter un curseur clignotant au terminal"""
        self.cursor_visible = True
        self.blink_cursor()
    
    def blink_cursor(self):
        """Faire clignoter le curseur"""
        if hasattr(self, 'results_text'):
            cursor = "█" if self.cursor_visible else " "
            # Simulation simple du curseur
            self.cursor_visible = not self.cursor_visible
            self.root.after(800, self.blink_cursor)
    
    def draw_network_visualization(self):
        """Dessiner une visualisation du réseau"""
        if hasattr(self, 'viz_canvas'):
            # Nettoyer le canvas
            self.viz_canvas.delete("all")
            
            # Dimensions du canvas
            width = 300
            height = 200
            
            # Dessiner un fond avec grille cyber
            for i in range(0, width, 20):
                self.viz_canvas.create_line(i, 0, i, height, fill='#003300', width=1)
            for i in range(0, height, 20):
                self.viz_canvas.create_line(0, i, width, i, fill='#003300', width=1)
            
            # Dessiner des nœuds de réseau
            import math
            center_x, center_y = width//2, height//2
            
            # Nœud central (boss)
            self.viz_canvas.create_oval(center_x-15, center_y-15, center_x+15, center_y+15,
                                       fill='#ff0040', outline='#ffffff', width=3)
            self.viz_canvas.create_text(center_x, center_y, text="BOSS", fill='#ffffff', font=('Arial', 8, 'bold'))
            
            # Nœuds satellites
            satellites = [
                (center_x-80, center_y-50, "LT1", "#ff8000"),
                (center_x+80, center_y-50, "LT2", "#ff8000"), 
                (center_x-80, center_y+50, "OP1", "#4000ff"),
                (center_x+80, center_y+50, "OP2", "#4000ff"),
                (center_x, center_y-80, "INF", "#00ff80")
            ]
            
            for x, y, label, color in satellites:
                # Ligne vers le centre
                self.viz_canvas.create_line(center_x, center_y, x, y, fill='#00ffff', width=2)
                # Nœud
                self.viz_canvas.create_oval(x-10, y-10, x+10, y+10,
                                           fill=color, outline='#ffffff', width=2)
                self.viz_canvas.create_text(x, y, text=label, fill='#ffffff', font=('Arial', 7, 'bold'))
            
            # Titre de la visualisation
            self.viz_canvas.create_text(width//2, 20, text="RÉSEAU CRIMINEL DÉTECTÉ", 
                                       fill='#ff00ff', font=('Courier New', 12, 'bold'))
    
    def update_network_visualization(self):
        """Mettre à jour la visualisation du réseau"""
        # Redessiner avec les nouvelles connexions découvertes
        self.draw_network_visualization()
        
        # Ajouter des effets pour les connexions découvertes
        discovered_count = len(self.discovered_connections)
        if discovered_count > 0:
            # Ajouter un effet de pulsation
            self.viz_canvas.create_text(150, 180, 
                                       text=f"CONNEXIONS: {discovered_count}",
                                       fill='#00ff00', font=('Courier New', 10, 'bold'))
    
    def trigger_victory_effects(self):
        """Déclencher les effets spéciaux de victoire"""
        # Animation de clignotement du titre
        self.victory_animation_count = 0
        self.animate_victory_title()
        
        # Afficher le message de victoire après un délai
        self.root.after(2000, self.show_victory)
    
    def animate_victory_title(self):
        """Animer le titre pour la victoire"""
        if self.victory_animation_count < 10:
            colors = ['#ff0000', '#00ff00', '#0000ff', '#ffff00', '#ff00ff', '#00ffff']
            color = colors[self.victory_animation_count % len(colors)]
            self.title_label.configure(fg=color, font=('Impact', 28, 'bold'))
            
            self.victory_animation_count += 1
            self.root.after(200, self.animate_victory_title)
        else:
            # Retour à la normale
            self.title_label.configure(fg='#00ffff', font=('Impact', 24, 'bold'))
