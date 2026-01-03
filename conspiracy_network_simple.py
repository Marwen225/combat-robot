#!/usr/bin/env python3
"""
🕸️ RÉSEAU DE CONSPIRATION - VERSION GRAPHIQUE SIMPLE 🕸️
Version simplifiée et fonctionnelle
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from conspiracy_network import ConspiracyNetwork

class SimpleConspiracyGUI:
    def __init__(self):
        # Initialiser le jeu
        self.game = ConspiracyNetwork()
        
        # Interface graphique
        self.root = tk.Tk()
        self.setup_gui()
        
    def setup_gui(self):
        """Configuration simple de l'interface"""
        self.root.title("🕸️ RÉSEAU DE CONSPIRATION")
        self.root.geometry("1200x700")
        self.root.configure(bg='#0a0a0a')
        
        # Header
        header = tk.Frame(self.root, bg='#0a0a0a')
        header.pack(fill=tk.X, pady=10)
        
        title = tk.Label(header, text="🕸️ RÉSEAU DE CONSPIRATION 🕸️",
                        font=('Arial', 20, 'bold'), 
                        fg='#00ffff', bg='#0a0a0a')
        title.pack(pady=10)
        
        # Scores
        score_frame = tk.Frame(header, bg='#0a0a0a')
        score_frame.pack(fill=tk.X, pady=5)
        
        self.score_label = tk.Label(score_frame, text=f"🏆 Score: {self.game.game_score}",
                                   font=('Arial', 12, 'bold'),
                                   fg='#00ff00', bg='#0a0a0a')
        self.score_label.pack(side=tk.LEFT, padx=20)
        
        self.points_label = tk.Label(score_frame, text=f"💡 Points: {self.game.investigation_points}",
                                    font=('Arial', 12, 'bold'),
                                    fg='#ffff00', bg='#0a0a0a')
        self.points_label.pack(side=tk.LEFT, padx=20)
        
        criminals = sum(1 for p in self.game.people.values() if p.is_criminal)
        exposed = len(self.game.exposed_criminals)
        self.progress_label = tk.Label(score_frame, text=f"🎯 Progression: {exposed}/{criminals}",
                                      font=('Arial', 12, 'bold'),
                                      fg='#ff00aa', bg='#0a0a0a')
        self.progress_label.pack(side=tk.LEFT, padx=20)
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#0a0a0a')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Boutons à gauche
        self.setup_buttons(main_frame)
        
        # Résultats à droite
        self.setup_results(main_frame)
        
    def setup_buttons(self, parent):
        """Configuration des boutons d'action"""
        button_frame = tk.Frame(parent, bg='#1a1a1a', relief=tk.RAISED, bd=2)
        button_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        tk.Label(button_frame, text="ACTIONS D'INVESTIGATION",
                font=('Arial', 14, 'bold'), fg='#00ffff', bg='#1a1a1a').pack(pady=10)
        
        actions = [
            ("📞 Analyser Appels", self.analyze_calls, "#00ffff"),
            ("📧 Examiner Emails", self.analyze_emails, "#00ffaa"),
            ("💰 Investiguer Transactions", self.analyze_transactions, "#ffff00"),
            ("🤝 Chercher Réunions", self.analyze_meetings, "#aa00ff"),
            ("🕸️ Analyser Réseau", self.analyze_network, "#ff00aa"),
            ("🔍 Rechercher Personne", self.search_person, "#00aaff"),
            ("🎯 Lancer Accusation", self.make_accusation, "#ff3300"),
        ]
        
        for text, command, color in actions:
            btn = tk.Button(button_frame, text=text, command=command,
                          bg=color, fg='#000000', font=('Arial', 11, 'bold'),
                          relief=tk.RAISED, bd=3, pady=10, width=20,
                          activebackground='#ffffff', activeforeground='#000000')
            btn.pack(fill=tk.X, padx=10, pady=5)
    
    def setup_results(self, parent):
        """Configuration de la zone de résultats"""
        result_frame = tk.Frame(parent, bg='#1a1a1a', relief=tk.RAISED, bd=2)
        result_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        tk.Label(result_frame, text="TERMINAL D'INVESTIGATION",
                font=('Arial', 14, 'bold'), fg='#00ffff', bg='#1a1a1a').pack(pady=10)
        
        self.result_text = scrolledtext.ScrolledText(result_frame,
                                                    bg='#0f0f0f', fg='#00ff00',
                                                    font=('Courier', 10),
                                                    wrap=tk.WORD,
                                                    insertbackground='#00ff00',
                                                    selectbackground='#333333',
                                                    selectforeground='#00ffff')
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Message de bienvenue
        welcome = """🕸️ BIENVENUE DÉTECTIVE ! 🕸️

🎯 MISSION: Démanteler un réseau criminel international

Utilisez les boutons à gauche pour mener votre investigation.
Analysez les données, trouvez les connexions, exposez les criminels !

⚠️ Attention: Les fausses accusations coûtent des points !

Commencez votre investigation...
"""
        self.add_result(welcome)
    
    def add_result(self, text):
        """Ajouter du texte aux résultats"""
        self.result_text.insert(tk.END, text + "\n\n")
        self.result_text.see(tk.END)
    
    def update_dashboard(self):
        """Mettre à jour les scores"""
        self.score_label.config(text=f"🏆 Score: {self.game.game_score}")
        self.points_label.config(text=f"💡 Points: {self.game.investigation_points}")
        
        criminals = sum(1 for p in self.game.people.values() if p.is_criminal)
        exposed = len(self.game.exposed_criminals)
        self.progress_label.config(text=f"🎯 Progression: {exposed}/{criminals}")
        
        if exposed == criminals:
            messagebox.showinfo("🏆 VICTOIRE!", 
                              f"Félicitations ! Vous avez démantelé tout le réseau !\n\nScore final: {self.game.game_score}")
    
    def check_points(self, cost):
        """Vérifier les points d'investigation"""
        if self.game.investigation_points < cost:
            messagebox.showerror("Points insuffisants", 
                               f"Cette action coûte {cost} points.\nVous n'en avez que {self.game.investigation_points}!")
            return False
        return True
    
    def analyze_calls(self):
        """Analyser les appels"""
        if not self.check_points(10):
            return
        
        result = "📞 ANALYSE DES APPELS TÉLÉPHONIQUES\n" + "="*50 + "\n\n"
        
        self.game.investigation_points -= 10
        calls = [a for a in self.game.activities if a.activity_type.value == "call"]
        
        for call in calls:
            from_person = self.game.people[call.from_person]
            to_person = self.game.people[call.to_person]
            
            result += f"📅 {call.timestamp.strftime('%d/%m/%Y %H:%M')}\n"
            result += f"👤 {from_person.name} → {to_person.name}\n"
            result += f"💬 '{call.content}'\n"
            result += f"📍 {call.location}\n"
            
            connection = tuple(sorted([call.from_person, call.to_person]))
            if connection not in self.game.discovered_connections:
                self.game.discovered_connections.add(connection)
                self.game.game_score += 10
                result += "🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+10 points)\n"
            
            result += "-" * 30 + "\n"
        
        self.add_result(result)
        self.update_dashboard()
    
    def analyze_emails(self):
        """Analyser les emails"""
        if not self.check_points(15):
            return
        
        result = "📧 ANALYSE DES EMAILS\n" + "="*50 + "\n\n"
        
        self.game.investigation_points -= 15
        emails = [a for a in self.game.activities if a.activity_type.value == "email"]
        
        for email in emails:
            from_person = self.game.people[email.from_person]
            to_person = self.game.people[email.to_person]
            
            result += f"📅 {email.timestamp.strftime('%d/%m/%Y %H:%M')}\n"
            result += f"👤 DE: {from_person.name}\n"
            result += f"👤 VERS: {to_person.name}\n"
            
            if email.encrypted:
                result += "🔐 EMAIL CHIFFRÉ - Contenu partiellement décodé\n"
                if self.game.investigation_points >= 20:
                    decode = messagebox.askyesno("Décodage", "Décoder complètement cet email?\nCoût: 20 points")
                    if decode:
                        self.game.investigation_points -= 20
                        self.game.game_score += 25
                        result += f"💬 DÉCODÉ: '{email.content}'\n"
                        result += "🔓 Email décodé avec succès! (+25 points)\n"
                    else:
                        result += f"💬 '{email.content[:20]}...'\n"
                else:
                    result += f"💬 '{email.content[:20]}...'\n"
            else:
                result += f"💬 '{email.content}'\n"
            
            connection = tuple(sorted([email.from_person, email.to_person]))
            if connection not in self.game.discovered_connections:
                self.game.discovered_connections.add(connection)
                self.game.game_score += 15
                result += "🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+15 points)\n"
            
            result += "-" * 30 + "\n"
        
        self.add_result(result)
        self.update_dashboard()
    
    def analyze_transactions(self):
        """Analyser les transactions"""
        if not self.check_points(20):
            return
        
        result = "💰 ANALYSE DES TRANSACTIONS\n" + "="*50 + "\n\n"
        
        self.game.investigation_points -= 20
        transactions = [a for a in self.game.activities if a.activity_type.value == "transaction"]
        
        total_suspicious = 0
        
        for txn in transactions:
            from_person = self.game.people[txn.from_person]
            to_person = self.game.people[txn.to_person]
            
            result += f"📅 {txn.timestamp.strftime('%d/%m/%Y %H:%M')}\n"
            result += f"👤 DE: {from_person.name}\n"
            result += f"👤 VERS: {to_person.name}\n"
            result += f"💶 MONTANT: {txn.amount:,.2f} €\n"
            result += f"🏦 LIEU: {txn.location}\n"
            
            if txn.amount > 10000:
                result += "⚠️ TRANSACTION SUSPECTE - Montant élevé!\n"
                total_suspicious += txn.amount
                self.game.game_score += 20
            
            if "offshore" in txn.location.lower() or "suisse" in txn.location.lower():
                result += "🚨 PARADIS FISCAL DÉTECTÉ!\n"
                self.game.game_score += 30
            
            connection = tuple(sorted([txn.from_person, txn.to_person]))
            if connection not in self.game.discovered_connections:
                self.game.discovered_connections.add(connection)
                self.game.game_score += 15
                result += "🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+15 points)\n"
            
            result += "-" * 30 + "\n"
        
        if total_suspicious > 50000:
            result += f"🚨 ALERTE: {total_suspicious:,.2f} € de montants suspects!\n"
            self.game.game_score += 50
        
        self.add_result(result)
        self.update_dashboard()
    
    def analyze_meetings(self):
        """Analyser les réunions"""
        if not self.check_points(15):
            return
        
        result = "🤝 ANALYSE DES RÉUNIONS\n" + "="*50 + "\n\n"
        
        self.game.investigation_points -= 15
        meetings = [a for a in self.game.activities if a.activity_type.value == "meeting"]
        
        for meeting in meetings:
            from_person = self.game.people[meeting.from_person]
            to_person = self.game.people[meeting.to_person]
            
            result += f"📅 {meeting.timestamp.strftime('%d/%m/%Y %H:%M')}\n"
            result += f"👤 {from_person.name} & {to_person.name}\n"
            result += f"💬 SUJET: '{meeting.content}'\n"
            result += f"📍 LIEU: {meeting.location}\n"
            
            if "restaurant" in meeting.location.lower():
                result += "🍽️ Lieu public - Moins suspect\n"
            elif "entrepôt" in meeting.location.lower():
                result += "🏭 Entrepôt - TRÈS SUSPECT!\n"
                self.game.game_score += 40
            
            connection = tuple(sorted([meeting.from_person, meeting.to_person]))
            if connection not in self.game.discovered_connections:
                self.game.discovered_connections.add(connection)
                self.game.game_score += 15
                result += "🔗 NOUVELLE CONNEXION DÉCOUVERTE! (+15 points)\n"
            
            result += "-" * 30 + "\n"
        
        self.add_result(result)
        self.update_dashboard()
    
    def analyze_network(self):
        """Analyser le réseau"""
        if not self.check_points(25):
            return
        
        result = "🕸️ ANALYSE DU RÉSEAU\n" + "="*50 + "\n\n"
        
        self.game.investigation_points -= 25
        
        centrality = self.game.graph.betweenness_centrality()
        sorted_centrality = sorted(centrality.items(), key=lambda x: x[1], reverse=True)
        
        result += "🎯 PERSONNES LES PLUS CENTRALES:\n"
        for person_id, score in sorted_centrality[:5]:
            person = self.game.people[person_id]
            result += f"👤 {person.name} ({person.alias}) - Score: {score:.3f}\n"
            if score > 0.2:
                result += "   ⚠️ POSITION TRÈS INFLUENTE!\n"
                self.game.game_score += 30
        
        result += f"\n🔗 CONNEXIONS DÉCOUVERTES: {len(self.game.discovered_connections)}\n"
        for connection in self.game.discovered_connections:
            person_a = self.game.people[connection[0]]
            person_b = self.game.people[connection[1]]
            result += f"   {person_a.name} ↔ {person_b.name}\n"
        
        self.add_result(result)
        self.update_dashboard()
    
    def search_person(self):
        """Rechercher une personne"""
        if not self.check_points(10):
            return
        
        # Fenêtre de sélection
        search_window = tk.Toplevel(self.root)
        search_window.title("🔍 Recherche de Personne")
        search_window.geometry("400x300")
        search_window.configure(bg='#0a0a0a')
        
        tk.Label(search_window, text="Sélectionnez une personne:",
                bg='#0a0a0a', fg='#00ffff', font=('Arial', 12)).pack(pady=10)
        
        listbox = tk.Listbox(search_window, bg='#1a1a1a', fg='#00ff00',
                            selectbackground='#00ffff', selectforeground='#000000')
        for person in self.game.people.values():
            listbox.insert(tk.END, f"{person.name} ({person.alias})")
        listbox.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        def on_select():
            selection = listbox.curselection()
            if selection:
                index = selection[0]
                person_id = list(self.game.people.keys())[index]
                person = self.game.people[person_id]
                
                self.game.investigation_points -= 10
                
                result = f"📋 DOSSIER: {person.name}\n"
                result += f"🎭 ALIAS: {person.alias}\n"
                result += f"💼 RÔLE: {person.role}\n"
                result += f"⚠️ SUSPICION: {person.suspicion_level.name}\n"
                result += f"📞 TÉLÉPHONE: {person.phone}\n"
                result += f"📧 EMAIL: {person.email}\n"
                result += f"🏦 COMPTE: {person.bank_account}\n\n"
                
                result += "🔗 CONNEXIONS:\n"
                for conn_id in person.connections:
                    if conn_id in self.game.people:
                        connected = self.game.people[conn_id]
                        connection = tuple(sorted([person_id, conn_id]))
                        status = "✅" if connection in self.game.discovered_connections else "❓"
                        result += f"   {status} {connected.name}\n"
                
                self.add_result(result)
                self.update_dashboard()
                search_window.destroy()
        
        tk.Button(search_window, text="Rechercher (10 points)", command=on_select,
                 bg='#00aaff', fg='#000000', font=('Arial', 10, 'bold'),
                 activebackground='#ffffff', activeforeground='#000000').pack(pady=10)
    
    def make_accusation(self):
        """Lancer une accusation"""
        # Fenêtre d'accusation
        acc_window = tk.Toplevel(self.root)
        acc_window.title("🎯 Accusation")
        acc_window.geometry("500x400")
        acc_window.configure(bg='#0a0a0a')
        
        tk.Label(acc_window, text="QUI ACCUSEZ-VOUS?",
                bg='#0a0a0a', fg='#ff3300', font=('Arial', 14, 'bold')).pack(pady=10)
        
        available = [(id, p) for id, p in self.game.people.items() if id not in self.game.exposed_criminals]
        
        listbox = tk.Listbox(acc_window, bg='#1a1a1a', fg='#00ff00',
                            selectbackground='#ff3300', selectforeground='#ffffff')
        for person_id, person in available:
            listbox.insert(tk.END, f"{person.name} ({person.alias})")
        listbox.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        def confirm():
            selection = listbox.curselection()
            if not selection:
                messagebox.showwarning("Sélection", "Veuillez sélectionner une personne!")
                return
            
            index = selection[0]
            person_id, accused = available[index]
            
            # Calculer les preuves
            evidence = 0
            criminal_connections = 0
            for conn_id in accused.connections:
                if conn_id in self.game.people and self.game.people[conn_id].is_criminal:
                    conn = tuple(sorted([person_id, conn_id]))
                    if conn in self.game.discovered_connections:
                        criminal_connections += 1
            
            evidence += criminal_connections * 20
            
            suspicious_activities = 0
            for activity in self.game.activities:
                if (activity.from_person == person_id or activity.to_person == person_id):
                    if (activity.activity_type.value == "transaction" and activity.amount > 10000) or \
                       activity.encrypted or ("offshore" in activity.location.lower()):
                        suspicious_activities += 1
            
            evidence += suspicious_activities * 15
            
            confirm_msg = f"Accuser {accused.name}?\n\nPreuves: {evidence} points\n"
            confirm_msg += f"Connexions criminelles: {criminal_connections}\n"
            confirm_msg += f"Activités suspectes: {suspicious_activities}"
            
            if messagebox.askyesno("Confirmation", confirm_msg):
                if accused.is_criminal:
                    self.game.exposed_criminals.add(person_id)
                    points = evidence + 100
                    self.game.game_score += points
                    result = f"✅ SUCCÈS! {accused.name} EST UN CRIMINEL!\n🏆 +{points} points\n"
                    
                    if person_id == "BOSS001":
                        result += "🎊 Vous avez exposé le chef du réseau!\n"
                        self.game.game_score += 500
                else:
                    self.game.game_score -= 50
                    self.game.investigation_points -= 20
                    result = f"❌ ERREUR! {accused.name} est innocent!\n🔻 -50 points, -20 points d'investigation\n"
                
                self.add_result(result)
                self.update_dashboard()
                acc_window.destroy()
        
        tk.Button(acc_window, text="🎯 CONFIRMER ACCUSATION", command=confirm,
                 bg='#ff3300', fg='#ffffff', font=('Arial', 12, 'bold'),
                 activebackground='#ffffff', activeforeground='#ff3300').pack(pady=20)
    
    def run(self):
        """Lancer le jeu"""
        self.root.mainloop()

if __name__ == "__main__":
    try:
        game = SimpleConspiracyGUI()
        game.run()
    except Exception as e:
        print(f"Erreur: {e}")
        import traceback
        traceback.print_exc()
