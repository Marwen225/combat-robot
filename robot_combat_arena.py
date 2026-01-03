#!/usr/bin/env python3
"""
🤖 ROBOT COMBAT ARENA 🤖
Jeu de combat de robots interactif et amusant !
Contrôlez vos robots en temps réel et regardez-les s'affronter !

Auteur: GitHub Copilot
Date: Novembre 2025
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import random
import math
import time
import datetime
from dataclasses import dataclass
from enum import Enum
from typing import List, Dict, Tuple, Optional
import threading
import json

class ActionType(Enum):
    MOVE_FORWARD = "move_forward"
    TURN_LEFT = "turn_left"
    TURN_RIGHT = "turn_right"
    FIRE = "fire"
    SCAN = "scan"
    WAIT = "wait"
    RETREAT = "retreat"
    CHARGE = "charge"
    SHIELD = "shield"
    BOOST = "boost"

class RobotState(Enum):
    IDLE = "idle"
    MOVING = "moving"
    FIRING = "firing"
    DAMAGED = "damaged"
    DESTROYED = "destroyed"
    SHIELDED = "shielded"
    BOOSTED = "boosted"

class GameMode(Enum):
    MANUAL = "manual"
    AUTO = "auto"
    MIXED = "mixed"

@dataclass
class RobotAction:
    action_type: ActionType
    duration: int = 1
    condition: str = "always"  # Condition pour exécuter l'action

@dataclass
class Position:
    x: float
    y: float

class Robot:
    def __init__(self, name: str, color: str, x: float, y: float):
        self.name = name
        self.color = color
        self.position = Position(x, y)
        self.angle = 0  # Direction en degrés
        self.health = 100
        self.energy = 100
        self.speed = 3
        self.damage = 25
        self.armor = 5
        self.state = RobotState.IDLE
        self.program: List[RobotAction] = []
        self.current_action_index = 0
        self.action_timer = 0
        self.scan_data = {}
        self.kills = 0
        self.wins = 0
        self.experience = 0
        
        # Nouvelles capacités
        self.shield_power = 0
        self.boost_timer = 0
        self.last_fire_time = 0
        self.fire_cooldown = 1.0  # secondes
        
        # Mode de contrôle
        self.control_mode = GameMode.MANUAL
        self.manual_commands = []
        
        # Capteurs
        self.radar_range = 120
        self.weapon_range = 100
        self.last_seen_enemy = None
        
        # Animations
        self.animation_timer = 0
        self.trail_positions = []
        
    def reset_for_battle(self, x: float, y: float):
        """Remet le robot à zéro pour un nouveau combat"""
        self.position = Position(x, y)
        self.angle = random.randint(0, 360)
        self.health = 100
        self.energy = 100
        self.state = RobotState.IDLE
        self.current_action_index = 0
        self.action_timer = 0
        self.scan_data = {}
        self.last_seen_enemy = None
        self.shield_power = 0
        self.boost_timer = 0
        self.last_fire_time = 0
        self.manual_commands = []
        self.trail_positions = []
    
    def add_manual_command(self, command: str):
        """Ajoute une commande manuelle"""
        self.manual_commands.append(command)
    
    def process_manual_commands(self, arena_width: int, arena_height: int, enemies: List['Robot']) -> bool:
        """Traite les commandes manuelles"""
        if not self.manual_commands:
            return False
        
        command = self.manual_commands.pop(0)
        current_time = time.time()
        
        if command == "forward":
            self._move_forward(arena_width, arena_height)
        elif command == "left":
            self.angle = (self.angle - 30) % 360
            self.energy -= 1
        elif command == "right":
            self.angle = (self.angle + 30) % 360
            self.energy -= 1
        elif command == "fire":
            if current_time - self.last_fire_time >= self.fire_cooldown:
                self._fire(enemies)
                self.last_fire_time = current_time
        elif command == "shield":
            self._activate_shield()
        elif command == "boost":
            self._activate_boost()
        elif command == "scan":
            self._scan(enemies)
        
        return True
    
    def add_experience(self, points: int):
        """Ajoute de l'expérience et améliore le robot"""
        self.experience += points
        level_ups = self.experience // 100
        
        if level_ups > 0:
            self.health += level_ups * 5
            self.damage += level_ups * 2
            self.armor += level_ups * 1
            self.speed += level_ups * 0.1
    
    def execute_current_action(self, arena_width: int, arena_height: int, enemies: List['Robot']) -> bool:
        """Exécute l'action courante du programme ou les commandes manuelles"""
        if self.health <= 0:
            return False
        
        # Traiter d'abord les commandes manuelles
        if self.control_mode == GameMode.MANUAL and self.manual_commands:
            return self.process_manual_commands(arena_width, arena_height, enemies)
        
        # Mode automatique ou pas de commandes manuelles
        if not self.program:
            return False
        
        current_time = time.time()
        
        # Mettre à jour les timers
        if self.boost_timer > 0:
            self.boost_timer -= 0.1
            if self.boost_timer <= 0:
                self.state = RobotState.IDLE
        
        if self.shield_power > 0:
            self.shield_power -= 1
            if self.shield_power <= 0:
                self.state = RobotState.IDLE
        
        # Ajouter position à la traînée
        self.trail_positions.append((self.position.x, self.position.y))
        if len(self.trail_positions) > 5:
            self.trail_positions.pop(0)
        
        if self.action_timer <= 0:
            # Passer à l'action suivante
            self.current_action_index = (self.current_action_index + 1) % len(self.program)
            action = self.program[self.current_action_index]
            
            # Vérifier la condition
            if not self._check_condition(action.condition, enemies):
                return True
            
            self.action_timer = action.duration
            
            # Exécuter l'action avec plus d'intelligence
            if action.action_type == ActionType.MOVE_FORWARD:
                self._move_forward(arena_width, arena_height)
            elif action.action_type == ActionType.TURN_LEFT:
                self.angle = (self.angle - 45) % 360
                self.energy -= 1
            elif action.action_type == ActionType.TURN_RIGHT:
                self.angle = (self.angle + 45) % 360
                self.energy -= 1
            elif action.action_type == ActionType.FIRE:
                if current_time - self.last_fire_time >= self.fire_cooldown:
                    self._fire(enemies)
                    self.last_fire_time = current_time
            elif action.action_type == ActionType.SCAN:
                self._scan(enemies)
            elif action.action_type == ActionType.WAIT:
                self.energy = min(100, self.energy + 3)
                self.state = RobotState.IDLE
            elif action.action_type == ActionType.RETREAT:
                self._retreat(enemies, arena_width, arena_height)
            elif action.action_type == ActionType.CHARGE:
                self._charge(enemies, arena_width, arena_height)
            elif action.action_type == ActionType.SHIELD:
                self._activate_shield()
            elif action.action_type == ActionType.BOOST:
                self._activate_boost()
        
        self.action_timer -= 1
        return True
    
    def _check_condition(self, condition: str, enemies: List['Robot']) -> bool:
        """Vérifie si une condition est remplie"""
        if condition == "always":
            return True
        elif condition == "enemy_nearby":
            return any(self._distance_to(enemy) < 50 for enemy in enemies if enemy.health > 0)
        elif condition == "health_low":
            return self.health < 30
        elif condition == "enemy_in_range":
            return any(self._distance_to(enemy) < self.weapon_range for enemy in enemies if enemy.health > 0)
        elif condition == "no_enemy_visible":
            return not any(self._distance_to(enemy) < self.radar_range for enemy in enemies if enemy.health > 0)
        return True
    
    def _move_forward(self, arena_width: int, arena_height: int):
        """Fait avancer le robot"""
        if self.energy <= 0:
            return
        
        current_speed = self.speed
        if self.boost_timer > 0:
            current_speed *= 2
            self.state = RobotState.BOOSTED
        
        rad = math.radians(self.angle)
        new_x = self.position.x + math.cos(rad) * current_speed
        new_y = self.position.y + math.sin(rad) * current_speed
        
        # Garder dans l'arène avec rebond
        if new_x < 10 or new_x > arena_width - 10:
            self.angle = (180 - self.angle) % 360
            new_x = max(10, min(arena_width - 10, new_x))
        
        if new_y < 10 or new_y > arena_height - 10:
            self.angle = (-self.angle) % 360
            new_y = max(10, min(arena_height - 10, new_y))
        
        self.position.x = new_x
        self.position.y = new_y
        self.energy -= 1
        self.state = RobotState.MOVING
    
    def _fire(self, enemies: List['Robot']) -> bool:
        """Tire sur les ennemis à portée avec des effets visuels"""
        if self.energy < 15:
            return False
        
        self.state = RobotState.FIRING
        self.energy -= 15
        
        # Son et animation de tir
        self.animation_timer = 10
        
        # Chercher des ennemis à portée
        targets_hit = 0
        for enemy in enemies:
            if enemy.health <= 0:
                continue
            
            distance = self._distance_to(enemy)
            if distance <= self.weapon_range:
                # Calculer la précision avec angle
                angle_to_enemy = math.degrees(math.atan2(
                    enemy.position.y - self.position.y,
                    enemy.position.x - self.position.x
                )) % 360
                
                angle_diff = abs(self.angle - angle_to_enemy)
                if angle_diff > 180:
                    angle_diff = 360 - angle_diff
                
                accuracy = max(0.2, 1.0 - (distance / self.weapon_range) * 0.5 - (angle_diff / 90) * 0.3)
                
                if random.random() < accuracy:
                    # Calculer les dégâts
                    base_damage = self.damage + random.randint(-5, 5)
                    
                    # Réduction par le bouclier
                    if enemy.shield_power > 0:
                        base_damage = max(1, base_damage // 2)
                        enemy.shield_power -= 10
                    
                    # Réduction par l'armure
                    damage_dealt = max(1, base_damage - enemy.armor)
                    enemy.health -= damage_dealt
                    enemy.state = RobotState.DAMAGED
                    
                    if enemy.health <= 0:
                        enemy.state = RobotState.DESTROYED
                        self.kills += 1
                        self.add_experience(50)
                    
                    targets_hit += 1
        
        return targets_hit > 0
    
    def _scan(self, enemies: List['Robot']):
        """Scanne les ennemis à proximité"""
        self.scan_data = {}
        for enemy in enemies:
            if enemy.health <= 0:
                continue
            
            distance = self._distance_to(enemy)
            if distance <= self.radar_range:
                self.scan_data[enemy.name] = {
                    'distance': distance,
                    'health': enemy.health,
                    'position': (enemy.position.x, enemy.position.y)
                }
                self.last_seen_enemy = enemy
    
    def _retreat(self, enemies: List['Robot'], arena_width: int, arena_height: int):
        """Fuit les ennemis proches"""
        if not enemies:
            return
        
        # Trouver l'ennemi le plus proche
        closest_enemy = min((e for e in enemies if e.health > 0), 
                          key=lambda e: self._distance_to(e), default=None)
        
        if closest_enemy:
            # S'éloigner de l'ennemi
            dx = self.position.x - closest_enemy.position.x
            dy = self.position.y - closest_enemy.position.y
            
            if dx != 0 or dy != 0:
                self.angle = math.degrees(math.atan2(dy, dx))
                self._move_forward(arena_width, arena_height)
    
    def _charge(self, enemies: List['Robot'], arena_width: int, arena_height: int):
        """Charge vers l'ennemi le plus proche"""
        if not enemies:
            return
        
        closest_enemy = min((e for e in enemies if e.health > 0), 
                          key=lambda e: self._distance_to(e), default=None)
        
        if closest_enemy:
            # Se diriger vers l'ennemi
            dx = closest_enemy.position.x - self.position.x
            dy = closest_enemy.position.y - self.position.y
            
            if dx != 0 or dy != 0:
                self.angle = math.degrees(math.atan2(dy, dx))
                self._move_forward(arena_width, arena_height)
    
    def _activate_shield(self):
        """Active le bouclier"""
        if self.energy >= 20:
            self.shield_power = 50
            self.energy -= 20
            self.state = RobotState.SHIELDED
    
    def _activate_boost(self):
        """Active le boost de vitesse"""
        if self.energy >= 25:
            self.boost_timer = 30  # 3 secondes à 10 FPS
            self.energy -= 25
            self.state = RobotState.BOOSTED
    
    def _distance_to(self, other: 'Robot') -> float:
        """Calcule la distance à un autre robot"""
        dx = self.position.x - other.position.x
        dy = self.position.y - other.position.y
        return math.sqrt(dx*dx + dy*dy)

class RobotCombatArena:
    def __init__(self):
        self.root = tk.Tk()
        
        # Variables de jeu
        self.robots: List[Robot] = []
        self.battle_running = False
        self.arena_width = 700
        self.arena_height = 500
        self.battle_thread = None
        self.selected_robot = None
        self.game_mode = GameMode.MANUAL
        
        # Variables d'interface
        self.mouse_x = 0
        self.mouse_y = 0
        self.explosions = []
        self.projectiles = []
        
        self.setup_gui()
        self._create_default_robots()
        self._setup_controls()
        
    def setup_gui(self):
        """Configuration de l'interface améliorée"""
        self.root.title("🤖 ROBOT COMBAT ARENA - ÉDITION INTERACTIVE")
        self.root.geometry("1600x900")
        self.root.configure(bg='#000011')
        
        # Style cyberpunk
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Cyber.TFrame', background='#001122')
        style.configure('Cyber.TLabel', background='#001122', foreground='#00ffaa')
        style.configure('Cyber.TButton', background='#003344', foreground='#ffffff')
        
        # Header avec effets
        header = tk.Frame(self.root, bg='#000011', height=60)
        header.pack(fill=tk.X, pady=5)
        header.pack_propagate(False)
        
        title = tk.Label(header, text="🚀 ROBOT COMBAT ARENA 🚀",
                        font=('Arial', 20, 'bold'), 
                        fg='#00ffaa', bg='#000011')
        title.pack(pady=10)
        
        subtitle = tk.Label(header, text="CONTRÔLE DIRECT • COMBAT EN TEMPS RÉEL • ACTION EXPLOSIVE",
                           font=('Arial', 10), fg='#ffaa00', bg='#000011')
        subtitle.pack()
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#000011')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Panel de contrôle (gauche)
        self.setup_control_panel(main_frame)
        
        # Arène centrale
        self.setup_arena_panel(main_frame)
        
        # Panel d'état (droite)
        self.setup_status_panel(main_frame)
        
    def setup_control_panel(self, parent):
        """Panel de contrôle interactif"""
        control_frame = tk.Frame(parent, bg='#001122', relief=tk.RAISED, bd=3)
        control_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        tk.Label(control_frame, text="🎮 CONTRÔLES",
                font=('Arial', 14, 'bold'), fg='#00ffaa', bg='#001122').pack(pady=10)
        
        # Sélection du robot
        tk.Label(control_frame, text="Robot Actif:", fg='#ffffff', bg='#001122').pack()
        self.robot_var = tk.StringVar()
        self.robot_combo = ttk.Combobox(control_frame, textvariable=self.robot_var, width=15)
        self.robot_combo.pack(pady=5)
        self.robot_combo.bind('<<ComboboxSelected>>', self._on_robot_selected)
        
        # Mode de jeu
        mode_frame = tk.Frame(control_frame, bg='#001122')
        mode_frame.pack(pady=10)
        
        tk.Label(mode_frame, text="Mode:", fg='#ffffff', bg='#001122').pack()
        self.mode_var = tk.StringVar(value="manual")
        
        tk.Radiobutton(mode_frame, text="🎮 Manuel", variable=self.mode_var,
                      value="manual", fg='#00ffaa', bg='#001122',
                      selectcolor='#003344', command=self._change_mode).pack(anchor=tk.W)
        
        tk.Radiobutton(mode_frame, text="🤖 Auto", variable=self.mode_var,
                      value="auto", fg='#ffaa00', bg='#001122',
                      selectcolor='#003344', command=self._change_mode).pack(anchor=tk.W)
        
        # Contrôles directs
        tk.Label(control_frame, text="🎮 COMMANDES DIRECTES",
                font=('Arial', 12, 'bold'), fg='#ffaa00', bg='#001122').pack(pady=(20,10))
        
        # Contrôles de mouvement
        move_frame = tk.Frame(control_frame, bg='#001122')
        move_frame.pack(pady=5)
        
        tk.Button(move_frame, text="↶", command=lambda: self._send_command("left"),
                 bg='#ffaa00', fg='#000000', font=('Arial', 16, 'bold'),
                 width=3, height=1).grid(row=1, column=0, padx=2)
        
        tk.Button(move_frame, text="↑", command=lambda: self._send_command("forward"),
                 bg='#00ffaa', fg='#000000', font=('Arial', 16, 'bold'),
                 width=3, height=1).grid(row=0, column=1, padx=2)
        
        tk.Button(move_frame, text="↷", command=lambda: self._send_command("right"),
                 bg='#ffaa00', fg='#000000', font=('Arial', 16, 'bold'),
                 width=3, height=1).grid(row=1, column=2, padx=2)
        
        # Actions de combat
        combat_frame = tk.Frame(control_frame, bg='#001122')
        combat_frame.pack(pady=10)
        
        buttons_data = [
            ("🔥 FIRE", "fire", "#ff0000"),
            ("🛡️ SHIELD", "shield", "#0088ff"),
            ("⚡ BOOST", "boost", "#ffff00"),
            ("📡 SCAN", "scan", "#ff8800"),
        ]
        
        for text, cmd, color in buttons_data:
            tk.Button(combat_frame, text=text, command=lambda c=cmd: self._send_command(c),
                     bg=color, fg='#000000' if color == "#ffff00" else '#ffffff',
                     font=('Arial', 10, 'bold'), width=12).pack(fill=tk.X, pady=2)
        
        # Raccourcis clavier
        tk.Label(control_frame, text="⌨️ RACCOURCIS",
                font=('Arial', 10, 'bold'), fg='#ffffff', bg='#001122').pack(pady=(20,5))
        
        shortcuts_text = """WASD - Mouvement
ESPACE - Tirer
Q - Bouclier
E - Boost
R - Scanner"""
        
        tk.Label(control_frame, text=shortcuts_text, fg='#aaaaaa', bg='#001122',
                font=('Courier', 8), justify=tk.LEFT).pack()
        
        # Actions rapides
        tk.Label(control_frame, text="⚡ ACTIONS RAPIDES",
                font=('Arial', 10, 'bold'), fg='#ff6600', bg='#001122').pack(pady=(20,5))
        
        quick_frame = tk.Frame(control_frame, bg='#001122')
        quick_frame.pack(fill=tk.X, padx=5)
        
        tk.Button(quick_frame, text="💥 BATAILLE!", command=self.start_instant_battle,
                 bg='#ff0000', fg='#ffffff', font=('Arial', 12, 'bold')).pack(fill=tk.X, pady=2)
        
        tk.Button(quick_frame, text="🎯 DUEL", command=self.start_duel_mode,
                 bg='#ff6600', fg='#ffffff', font=('Arial', 10, 'bold')).pack(fill=tk.X, pady=2)
        
        tk.Button(quick_frame, text="🔄 RESET", command=self.reset_arena,
                 bg='#0088ff', fg='#ffffff', font=('Arial', 10, 'bold')).pack(fill=tk.X, pady=2)
    
    def setup_arena_panel(self, parent):
        """Panel de l'arène interactive"""
        arena_frame = tk.Frame(parent, bg='#001122', relief=tk.RAISED, bd=3)
        arena_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)
        
        # Header de l'arène
        arena_header = tk.Frame(arena_frame, bg='#001122')
        arena_header.pack(fill=tk.X, pady=5)
        
        tk.Label(arena_header, text="⚔️ ARÈNE DE COMBAT INTERACTIVE ⚔️",
                font=('Arial', 16, 'bold'), fg='#ff6600', bg='#001122').pack()
        
        # Canvas interactif de l'arène
        self.arena_canvas = tk.Canvas(arena_frame, width=self.arena_width, height=self.arena_height,
                                     bg='#000033', highlightthickness=3, highlightcolor='#00ffaa',
                                     cursor="crosshair")
        self.arena_canvas.pack(pady=10)
        
        # Bind des événements souris
        self.arena_canvas.bind("<Button-1>", self._on_arena_click)
        self.arena_canvas.bind("<Button-3>", self._on_arena_right_click)
        self.arena_canvas.bind("<Motion>", self._on_arena_motion)
        self.arena_canvas.bind("<B1-Motion>", self._on_arena_drag)
        
        # Contrôles d'arène
        arena_controls = tk.Frame(arena_frame, bg='#001122')
        arena_controls.pack(fill=tk.X, pady=5)
        
        # Boutons d'action principaux
        main_controls = tk.Frame(arena_controls, bg='#001122')
        main_controls.pack()
        
        tk.Button(main_controls, text="🔥 BATAILLE ÉPIQUE!", command=self.start_epic_battle,
                 bg='#ff0000', fg='#ffffff', font=('Arial', 14, 'bold'),
                 width=15, height=2).pack(side=tk.LEFT, padx=5)
        
        tk.Button(main_controls, text="⏹️ STOP", command=self.stop_battle,
                 bg='#aa0000', fg='#ffffff', font=('Arial', 12, 'bold'),
                 width=8).pack(side=tk.LEFT, padx=5)
        
        tk.Button(main_controls, text="🎮 MODE LIBRE", command=self.free_play_mode,
                 bg='#00aa00', fg='#ffffff', font=('Arial', 12, 'bold'),
                 width=12).pack(side=tk.LEFT, padx=5)
        
        # Indicateurs d'état
        status_frame = tk.Frame(arena_controls, bg='#001122')
        status_frame.pack(fill=tk.X, pady=5)
        
        self.battle_status_label = tk.Label(status_frame, text="🟢 PRÊT POUR LE COMBAT",
                                           font=('Arial', 12, 'bold'), fg='#00ffaa', bg='#001122')
        self.battle_status_label.pack(side=tk.LEFT)
        
        self.fps_label = tk.Label(status_frame, text="FPS: 60",
                                 font=('Arial', 10), fg='#ffffff', bg='#001122')
        self.fps_label.pack(side=tk.RIGHT)
        
        # Dessiner l'arène initiale
        self._draw_arena_background()
    
    def setup_status_panel(self, parent):
        """Panel de statut en temps réel"""
        status_frame = tk.Frame(parent, bg='#001122', relief=tk.RAISED, bd=3)
        status_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        tk.Label(status_frame, text="📊 ÉTAT TEMPS RÉEL",
                font=('Arial', 14, 'bold'), fg='#00ffaa', bg='#001122').pack(pady=10)
        
        # Informations du robot sélectionné
        self.robot_info_frame = tk.Frame(status_frame, bg='#003344', relief=tk.RAISED, bd=2)
        self.robot_info_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(self.robot_info_frame, text="🤖 ROBOT ACTIF",
                font=('Arial', 12, 'bold'), fg='#ffaa00', bg='#003344').pack(pady=5)
        
        self.robot_name_label = tk.Label(self.robot_info_frame, text="Aucun robot sélectionné",
                                        font=('Arial', 10, 'bold'), fg='#ffffff', bg='#003344')
        self.robot_name_label.pack()
        
        # Barres de progression
        self.health_var = tk.IntVar()
        self.energy_var = tk.IntVar()
        
        tk.Label(self.robot_info_frame, text="❤️ Vie:", fg='#ff0000', bg='#003344').pack()
        self.health_bar = ttk.Progressbar(self.robot_info_frame, variable=self.health_var,
                                         maximum=100, style='red.Horizontal.TProgressbar')
        self.health_bar.pack(fill=tk.X, padx=5)
        
        tk.Label(self.robot_info_frame, text="⚡ Énergie:", fg='#ffff00', bg='#003344').pack()
        self.energy_bar = ttk.Progressbar(self.robot_info_frame, variable=self.energy_var,
                                         maximum=100, style='yellow.Horizontal.TProgressbar')
        self.energy_bar.pack(fill=tk.X, padx=5, pady=(0,5))
        
        # Stats des robots
        tk.Label(status_frame, text="📈 STATISTIQUES",
                font=('Arial', 12, 'bold'), fg='#ffffff', bg='#001122').pack(pady=(20,5))
        
        self.stats_text = scrolledtext.ScrolledText(status_frame, width=25, height=12,
                                                   bg='#000033', fg='#00ffaa',
                                                   font=('Courier', 9))
        self.stats_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Console de combat
        tk.Label(status_frame, text="⚔️ CONSOLE DE COMBAT",
                font=('Arial', 10, 'bold'), fg='#ff6600', bg='#001122').pack(pady=(10,5))
        
        self.battle_console = scrolledtext.ScrolledText(status_frame, width=25, height=8,
                                                       bg='#000000', fg='#00ff00',
                                                       font=('Courier', 8))
        self.battle_console.pack(fill=tk.X, padx=5, pady=5)
        
        # Boutons d'actions
        action_frame = tk.Frame(status_frame, bg='#001122')
        action_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Button(action_frame, text="➕ Nouveau", command=self.create_robot,
                 bg='#00aa00', fg='#ffffff', font=('Arial', 9, 'bold')).pack(fill=tk.X, pady=1)
        
        tk.Button(action_frame, text="⚙️ Personnaliser", command=self.customize_robot,
                 bg='#aa6600', fg='#ffffff', font=('Arial', 9, 'bold')).pack(fill=tk.X, pady=1)
        
        tk.Button(action_frame, text="🏆 Tournoi", command=self.start_tournament,
                 bg='#ffaa00', fg='#000000', font=('Arial', 9, 'bold')).pack(fill=tk.X, pady=1)
        
        tk.Button(action_frame, text="� Sauvegarder", command=self.save_game,
                 bg='#0088ff', fg='#ffffff', font=('Arial', 9, 'bold')).pack(fill=tk.X, pady=1)
    
    def _create_default_robots(self):
        """Crée des robots par défaut améliorés"""
        # Robot Berserker - Agressif et rapide
        berserker = Robot("🔥BERSERKER", "#ff0000", 100, 100)
        berserker.control_mode = GameMode.AUTO
        berserker.program = [
            RobotAction(ActionType.SCAN, 1, "always"),
            RobotAction(ActionType.BOOST, 1, "enemy_nearby"),
            RobotAction(ActionType.CHARGE, 3, "enemy_nearby"),
            RobotAction(ActionType.FIRE, 1, "enemy_in_range"),
            RobotAction(ActionType.MOVE_FORWARD, 2, "always"),
        ]
        
        # Robot Sniper - Défensif et précis
        sniper = Robot("🎯SNIPER", "#0066ff", 600, 400)
        sniper.control_mode = GameMode.AUTO
        sniper.damage = 35  # Plus de dégâts
        sniper.speed = 2    # Plus lent
        sniper.program = [
            RobotAction(ActionType.SCAN, 2, "always"),
            RobotAction(ActionType.SHIELD, 1, "enemy_nearby"),
            RobotAction(ActionType.FIRE, 1, "enemy_in_range"),
            RobotAction(ActionType.RETREAT, 2, "health_low"),
            RobotAction(ActionType.TURN_LEFT, 1, "no_enemy_visible"),
        ]
        
        # Robot contrôlé par le joueur
        player_robot = Robot("🎮JOUEUR", "#00ff00", 350, 250)
        player_robot.control_mode = GameMode.MANUAL
        player_robot.speed = 4      # Plus rapide
        player_robot.health = 120   # Plus résistant
        
        self.robots = [berserker, sniper, player_robot]
        self.selected_robot = player_robot
        self._update_robot_list()
        self._update_stats_display()
    
    def _setup_controls(self):
        """Configure les contrôles clavier"""
        self.root.bind('<KeyPress>', self._on_key_press)
        self.root.focus_set()  # Pour recevoir les événements clavier
    
    def _on_key_press(self, event):
        """Gère les touches du clavier"""
        if not self.selected_robot or self.selected_robot.control_mode != GameMode.MANUAL:
            return
        
        key = event.keysym.lower()
        
        if key in ['w', 'up']:
            self._send_command("forward")
        elif key in ['a', 'left']:
            self._send_command("left")
        elif key in ['d', 'right']:
            self._send_command("right")
        elif key == 'space':
            self._send_command("fire")
        elif key == 'q':
            self._send_command("shield")
        elif key == 'e':
            self._send_command("boost")
        elif key == 'r':
            self._send_command("scan")
    
    def _on_robot_selected(self, event=None):
        """Appelé quand un robot est sélectionné"""
        robot_name = self.robot_var.get()
        for robot in self.robots:
            if robot.name == robot_name:
                self.selected_robot = robot
                self._update_robot_info()
                break
    
    def _change_mode(self):
        """Change le mode de jeu"""
        if self.selected_robot:
            mode = self.mode_var.get()
            if mode == "manual":
                self.selected_robot.control_mode = GameMode.MANUAL
                self.game_mode = GameMode.MANUAL
            else:
                self.selected_robot.control_mode = GameMode.AUTO
                self.game_mode = GameMode.AUTO
    
    def _send_command(self, command: str):
        """Envoie une commande au robot sélectionné"""
        if self.selected_robot and self.selected_robot.control_mode == GameMode.MANUAL:
            self.selected_robot.add_manual_command(command)
            self._log_to_console(f"🎮 {command.upper()} -> {self.selected_robot.name}")
    
    def _on_arena_click(self, event):
        """Clic gauche sur l'arène - Déplacer le robot"""
        if self.selected_robot and self.selected_robot.control_mode == GameMode.MANUAL:
            target_x = event.x
            target_y = event.y
            
            # Calculer l'angle vers la cible
            dx = target_x - self.selected_robot.position.x
            dy = target_y - self.selected_robot.position.y
            
            if dx != 0 or dy != 0:
                angle = math.degrees(math.atan2(dy, dx))
                self.selected_robot.angle = angle
                
                # Ajouter des commandes pour aller vers la cible
                distance = math.sqrt(dx*dx + dy*dy)
                steps = int(distance / self.selected_robot.speed) + 1
                
                for _ in range(min(steps, 10)):  # Limite pour éviter le spam
                    self.selected_robot.add_manual_command("forward")
    
    def _on_arena_right_click(self, event):
        """Clic droit sur l'arène - Tirer vers la position"""
        if self.selected_robot and self.selected_robot.control_mode == GameMode.MANUAL:
            target_x = event.x
            target_y = event.y
            
            # Calculer l'angle vers la cible
            dx = target_x - self.selected_robot.position.x
            dy = target_y - self.selected_robot.position.y
            
            if dx != 0 or dy != 0:
                angle = math.degrees(math.atan2(dy, dx))
                self.selected_robot.angle = angle
                self.selected_robot.add_manual_command("fire")
    
    def _on_arena_motion(self, event):
        """Mouvement de la souris sur l'arène"""
        self.mouse_x = event.x
        self.mouse_y = event.y
    
    def _on_arena_drag(self, event):
        """Glissement sur l'arène"""
        # Pourrait être utilisé pour des capacités spéciales
        pass
    
    def _update_robot_list(self):
        """Met à jour la liste des robots dans la combobox"""
        robot_names = [robot.name for robot in self.robots]
        self.robot_combo['values'] = robot_names
        if robot_names and not self.robot_var.get():
            self.robot_var.set(robot_names[0])
    
    def add_action(self, action_type: ActionType):
        """Ajoute une action au programme du robot sélectionné"""
        selected_robot = self._get_selected_robot()
        if not selected_robot:
            return
        
        condition = self.condition_var.get()
        new_action = RobotAction(action_type, 1, condition)
        selected_robot.program.append(new_action)
        
        self._update_program_display()
        self._log_to_console(f"Action {action_type.value} ajoutée à {selected_robot.name}")
    
    def _get_selected_robot(self) -> Optional[Robot]:
        """Retourne le robot actuellement sélectionné"""
        robot_name = self.robot_var.get()
        for robot in self.robots:
            if robot.name == robot_name:
                return robot
        return None
    
    def _update_program_display(self):
        """Met à jour l'affichage du programme"""
        selected_robot = self._get_selected_robot()
        if not selected_robot:
            return
        
        self.program_text.delete(1.0, tk.END)
        for i, action in enumerate(selected_robot.program):
            # Ajouter un indicateur de sélection
            prefix = "► " if i == getattr(self, 'selected_action_index', -1) else "  "
            text = f"{prefix}{i+1}. {action.action_type.value.replace('_', ' ').title()}"
            if action.condition != "always":
                text += f" (si {action.condition.replace('_', ' ')})"
            text += "\n"
            self.program_text.insert(tk.END, text)
        
        # Permettre la sélection d'actions dans le programme
        self.program_text.bind("<Button-1>", self._on_program_click)
    
    def clear_program(self):
        """Efface le programme du robot sélectionné"""
        selected_robot = self._get_selected_robot()
        if selected_robot:
            selected_robot.program = []
            self._update_program_display()
            self._log_to_console(f"Programme de {selected_robot.name} effacé")
    
    def save_program(self):
        """Sauvegarde le programme du robot"""
        selected_robot = self._get_selected_robot()
        if not selected_robot:
            return
        
        try:
            program_data = []
            for action in selected_robot.program:
                program_data.append({
                    'action_type': action.action_type.value,
                    'duration': action.duration,
                    'condition': action.condition
                })
            
            filename = f"{selected_robot.name}_program.json"
            with open(filename, 'w') as f:
                json.dump(program_data, f, indent=2)
            
            self._log_to_console(f"Programme sauvé: {filename}")
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de sauver: {e}")
    
    def load_program(self):
        """Charge un programme depuis un fichier"""
        selected_robot = self._get_selected_robot()
        if not selected_robot:
            return
        
        try:
            from tkinter import filedialog
            filename = filedialog.askopenfilename(
                title="Charger un programme",
                filetypes=[("JSON files", "*.json")]
            )
            
            if filename:
                with open(filename, 'r') as f:
                    program_data = json.load(f)
                
                selected_robot.program = []
                for action_data in program_data:
                    action_type = ActionType(action_data['action_type'])
                    duration = action_data.get('duration', 1)
                    condition = action_data.get('condition', 'always')
                    selected_robot.program.append(RobotAction(action_type, duration, condition))
                
                self._update_program_display()
                self._log_to_console(f"Programme chargé: {filename}")
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de charger: {e}")
    
    def start_instant_battle(self):
        """Démarre une bataille instantanée"""
        if self.battle_running:
            return
        
        active_robots = [r for r in self.robots if r.health > 0]
        if len(active_robots) < 2:
            messagebox.showwarning("Attention", "Il faut au moins 2 robots pour une bataille!")
            return
        
        self.battle_running = True
        self.battle_status_label.config(text="🔥 BATAILLE EN COURS!", fg='#ff0000')
        self._log_to_console("� BATAILLE INSTANTANÉE LANCÉE!")
        
        # Réinitialiser les positions
        positions = [
            (100, 100), (600, 100), (100, 400), 
            (600, 400), (350, 250), (200, 250), (500, 250)
        ]
        
        for i, robot in enumerate(self.robots):
            if i < len(positions):
                robot.reset_for_battle(positions[i][0], positions[i][1])
        
        # Démarrer la boucle de bataille améliorée
        self.battle_thread = threading.Thread(target=self._enhanced_battle_loop, daemon=True)
        self.battle_thread.start()
    
    def start_epic_battle(self):
        """Démarre une bataille épique avec effets spéciaux"""
        self._log_to_console("💥 PRÉPARATION BATAILLE ÉPIQUE!")
        self._log_to_console("⚡ Activation des systèmes de combat...")
        self._log_to_console("🛡️ Boucliers énergétiques activés...")
        self._log_to_console("🔥 Armes chargées!")
        
        # Donner des bonus aux robots
        for robot in self.robots:
            robot.energy = 100
            robot.health = min(120, robot.health + 20)  # Bonus de vie
        
        self.start_instant_battle()
    
    def start_duel_mode(self):
        """Mode duel 1v1"""
        if len(self.robots) < 2:
            messagebox.showwarning("Attention", "Il faut au moins 2 robots!")
            return
        
        # Fenêtre de sélection rapide
        duel_window = tk.Toplevel(self.root)
        duel_window.title("🎯 MODE DUEL")
        duel_window.geometry("350x200")
        duel_window.configure(bg='#000011')
        
        tk.Label(duel_window, text="⚔️ SÉLECTIONNEZ 2 COMBATTANTS",
                font=('Arial', 14, 'bold'), fg='#ff6600', bg='#000011').pack(pady=10)
        
        # Variables
        robot1_var = tk.StringVar(value=self.robots[0].name)
        robot2_var = tk.StringVar(value=self.robots[1].name if len(self.robots) > 1 else self.robots[0].name)
        
        robot_names = [r.name for r in self.robots]
        
        # Combos
        tk.Label(duel_window, text="Combattant 1:", fg='#ffffff', bg='#000011').pack()
        ttk.Combobox(duel_window, textvariable=robot1_var, values=robot_names).pack(pady=5)
        
        tk.Label(duel_window, text="Combattant 2:", fg='#ffffff', bg='#000011').pack()
        ttk.Combobox(duel_window, textvariable=robot2_var, values=robot_names).pack(pady=5)
        
        def launch_duel():
            name1, name2 = robot1_var.get(), robot2_var.get()
            if name1 == name2:
                messagebox.showwarning("Erreur", "Sélectionnez 2 robots différents!")
                return
            
            # Sauvegarder et filtrer
            self.backup_robots = self.robots.copy()
            robot1 = next(r for r in self.robots if r.name == name1)
            robot2 = next(r for r in self.robots if r.name == name2)
            
            self.robots = [robot1, robot2]
            robot1.reset_for_battle(200, 250)
            robot2.reset_for_battle(500, 250)
            
            self._update_robot_list()
            self.start_instant_battle()
            duel_window.destroy()
        
        tk.Button(duel_window, text="⚔️ DUEL!", command=launch_duel,
                 bg='#ff0000', fg='#ffffff', font=('Arial', 12, 'bold')).pack(pady=15)
    
    def free_play_mode(self):
        """Mode jeu libre - contrôle total"""
        self.battle_running = False
        self.battle_status_label.config(text="🎮 MODE LIBRE ACTIVÉ", fg='#00ffaa')
        self._log_to_console("🎮 MODE LIBRE: Contrôlez vos robots!")
        self._log_to_console("💡 Utilisez WASD + Souris + Raccourcis")
        
        # Restaurer tous les robots si on était en duel
        if hasattr(self, 'backup_robots'):
            self.robots = self.backup_robots
            self._update_robot_list()
        
        # Remettre le robot joueur en manuel
        if self.selected_robot:
            self.selected_robot.control_mode = GameMode.MANUAL
            self.mode_var.set("manual")
    
    def stop_battle(self):
        """Arrête la bataille"""
        self.battle_running = False
        self._log_to_console("⏹️ Bataille arrêtée")
    
    def reset_arena(self):
        """Remet l'arène à zéro"""
        self.stop_battle()
        for robot in self.robots:
            robot.reset_for_battle(random.randint(50, self.arena_width-50),
                                 random.randint(50, self.arena_height-50))
        self._draw_arena()
        self._update_stats_display()
    
    def _enhanced_battle_loop(self):
        """Boucle de bataille améliorée avec effets visuels"""
        battle_time = 0
        max_battle_time = 6000  # 10 minutes
        fps_counter = 0
        fps_start_time = time.time()
        
        while self.battle_running and battle_time < max_battle_time:
            loop_start = time.time()
            
            # Robots actifs
            active_robots = [r for r in self.robots if r.health > 0]
            
            # Vérifier fin de bataille
            if len(active_robots) <= 1:
                if active_robots:
                    winner = active_robots[0]
                    winner.wins += 1
                    winner.add_experience(100)
                    self._log_to_console(f"🏆 {winner.name} REMPORTE LA VICTOIRE!")
                    self.battle_status_label.config(text=f"🏆 VICTOIRE: {winner.name}", fg='#ffaa00')
                else:
                    self._log_to_console("� DESTRUCTION MUTUELLE!")
                    self.battle_status_label.config(text="💀 MATCH NUL", fg='#888888')
                break
            
            # Faire agir tous les robots
            for robot in active_robots:
                enemies = [r for r in active_robots if r != robot]
                robot.execute_current_action(self.arena_width, self.arena_height, enemies)
            
            # Mettre à jour l'affichage
            self.root.after(0, self._draw_enhanced_arena)
            self.root.after(0, self._update_all_displays)
            
            # Calculer FPS
            fps_counter += 1
            current_time = time.time()
            if current_time - fps_start_time >= 1.0:
                fps = fps_counter / (current_time - fps_start_time)
                self.root.after(0, lambda: self.fps_label.config(text=f"FPS: {fps:.1f}"))
                fps_counter = 0
                fps_start_time = current_time
            
            # Limiter à 60 FPS
            elapsed = time.time() - loop_start
            if elapsed < 1/60:
                time.sleep(1/60 - elapsed)
            
            battle_time += 1
        
        if battle_time >= max_battle_time:
            self._log_to_console("⏰ LIMITE DE TEMPS ATTEINTE!")
            self.battle_status_label.config(text="⏰ TEMPS ÉCOULÉ", fg='#ffaa00')
        
        self.battle_running = False
        self.battle_status_label.config(text="🟢 PRÊT POUR LE COMBAT", fg='#00ffaa')
    
    def _draw_arena_background(self):
        """Dessine l'arrière-plan de l'arène"""
        self.arena_canvas.delete("background")
        
        # Grille cyberpunk
        for i in range(0, self.arena_width, 50):
            self.arena_canvas.create_line(i, 0, i, self.arena_height, 
                                        fill="#001144", width=1, tags="background")
        for i in range(0, self.arena_height, 50):
            self.arena_canvas.create_line(0, i, self.arena_width, i, 
                                        fill="#001144", width=1, tags="background")
        
        # Bordures renforcées
        self.arena_canvas.create_rectangle(0, 0, self.arena_width, self.arena_height,
                                         outline="#00ffaa", width=4, tags="background")
        
        # Zones de danger aux coins
        danger_zones = [(0, 0, 80, 80), (self.arena_width-80, 0, self.arena_width, 80),
                       (0, self.arena_height-80, 80, self.arena_height), 
                       (self.arena_width-80, self.arena_height-80, self.arena_width, self.arena_height)]
        
        for x1, y1, x2, y2 in danger_zones:
            self.arena_canvas.create_rectangle(x1, y1, x2, y2,
                                             fill="#330000", outline="#ff0000", 
                                             width=2, tags="background")
    
    def _draw_enhanced_arena(self):
        """Dessine l'arène avec effets visuels avancés"""
        # Effacer les éléments dynamiques
        self.arena_canvas.delete("robot")
        self.arena_canvas.delete("effect")
        self.arena_canvas.delete("ui")
        
        # Dessiner les traînées des robots
        for robot in self.robots:
            if robot.health <= 0 or len(robot.trail_positions) < 2:
                continue
            
            # Traînée de mouvement
            for i in range(1, len(robot.trail_positions)):
                alpha = i / len(robot.trail_positions)
                prev_x, prev_y = robot.trail_positions[i-1]
                curr_x, curr_y = robot.trail_positions[i]
                
                self.arena_canvas.create_line(prev_x, prev_y, curr_x, curr_y,
                                            fill=robot.color, width=int(alpha * 3),
                                            tags="effect")
        
        # Dessiner les robots avec effets
        for robot in self.robots:
            if robot.health <= 0:
                continue
            
            x, y = robot.position.x, robot.position.y
            
            # Effet de bouclier
            if robot.shield_power > 0:
                shield_radius = 20 + (robot.shield_power / 5)
                self.arena_canvas.create_oval(x-shield_radius, y-shield_radius,
                                            x+shield_radius, y+shield_radius,
                                            outline="#0088ff", width=3, tags="effect")
            
            # Effet de boost
            if robot.boost_timer > 0:
                for i in range(3):
                    offset = i * 5
                    self.arena_canvas.create_oval(x-offset, y-offset, x+offset, y+offset,
                                                outline="#ffff00", width=2, tags="effect")
            
            # Corps du robot (plus gros et détaillé)
            size = 12
            self.arena_canvas.create_oval(x-size, y-size, x+size, y+size,
                                        fill=robot.color, outline="#ffffff",
                                        width=3, tags="robot")
            
            # Centre du robot
            self.arena_canvas.create_oval(x-3, y-3, x+3, y+3,
                                        fill="#ffffff", tags="robot")
            
            # Direction et canon
            rad = math.radians(robot.angle)
            end_x = x + math.cos(rad) * 20
            end_y = y + math.sin(rad) * 20
            self.arena_canvas.create_line(x, y, end_x, end_y,
                                        fill="#ffffff", width=4, tags="robot")
            
            # Nom du robot avec style
            self.arena_canvas.create_text(x, y-30, text=robot.name,
                                        fill="#ffffff", font=('Arial', 9, 'bold'),
                                        tags="robot")
            
            # Barres de vie et énergie améliorées
            bar_width = 30
            bar_height = 5
            
            # Barre de vie
            health_percent = robot.health / 100
            self.arena_canvas.create_rectangle(x-bar_width//2, y+18,
                                             x+bar_width//2, y+18+bar_height,
                                             fill="#330000", outline="#ffffff",
                                             tags="robot")
            
            if health_percent > 0:
                health_color = "#00ff00" if health_percent > 0.5 else "#ffff00" if health_percent > 0.2 else "#ff0000"
                self.arena_canvas.create_rectangle(x-bar_width//2, y+18,
                                                 x-bar_width//2 + bar_width*health_percent,
                                                 y+18+bar_height,
                                                 fill=health_color, tags="robot")
            
            # Barre d'énergie
            energy_percent = robot.energy / 100
            self.arena_canvas.create_rectangle(x-bar_width//2, y+25,
                                             x+bar_width//2, y+25+bar_height,
                                             fill="#001133", outline="#ffffff",
                                             tags="robot")
            
            if energy_percent > 0:
                self.arena_canvas.create_rectangle(x-bar_width//2, y+25,
                                                 x-bar_width//2 + bar_width*energy_percent,
                                                 y+25+bar_height,
                                                 fill="#00aaff", tags="robot")
            
            # Effets d'état
            if robot.state == RobotState.FIRING and robot.animation_timer > 0:
                # Flash de tir
                self.arena_canvas.create_oval(x-8, y-8, x+8, y+8,
                                            fill="#ffff00", outline="#ff0000",
                                            width=2, tags="effect")
                robot.animation_timer -= 1
            
            elif robot.state == RobotState.DAMAGED:
                # Effet de dégâts
                self.arena_canvas.create_text(x+15, y-15, text="💥",
                                            font=('Arial', 16), tags="effect")
            
            # Indicateur de robot sélectionné
            if robot == self.selected_robot:
                self.arena_canvas.create_rectangle(x-size-5, y-size-5, x+size+5, y+size+5,
                                                 outline="#00ffaa", width=2, tags="ui")
        
        # Curseur interactif
        if self.selected_robot and self.selected_robot.control_mode == GameMode.MANUAL:
            self.arena_canvas.create_oval(self.mouse_x-5, self.mouse_y-5,
                                        self.mouse_x+5, self.mouse_y+5,
                                        outline="#00ffaa", width=2, tags="ui")
    
    def _update_all_displays(self):
        """Met à jour tous les affichages"""
        self._update_stats_display()
        self._update_robot_info()
    
    def _update_robot_info(self):
        """Met à jour les informations du robot sélectionné"""
        if self.selected_robot:
            self.robot_name_label.config(text=f"{self.selected_robot.name}")
            self.health_var.set(self.selected_robot.health)
            self.energy_var.set(self.selected_robot.energy)
        else:
            self.robot_name_label.config(text="Aucun robot sélectionné")
            self.health_var.set(0)
            self.energy_var.set(0)
    
    def _update_robot_list(self):
        """Met à jour la liste des robots"""
        robot_names = [robot.name for robot in self.robots]
        self.robot_combo['values'] = robot_names
        if robot_names and not self.robot_var.get():
            self.robot_var.set(robot_names[0])
            self.selected_robot = self.robots[0]
    
    def _update_stats_display(self):
        """Met à jour l'affichage des statistiques en temps réel"""
        self.stats_text.delete(1.0, tk.END)
        
        self.stats_text.insert(tk.END, "🤖 ÉTAT DES ROBOTS 🤖\n")
        self.stats_text.insert(tk.END, "="*25 + "\n\n")
        
        for robot in self.robots:
            # Couleur selon l'état
            if robot.health <= 0:
                status = "💀 DÉTRUIT"
            elif robot.health < 30:
                status = "🔴 CRITIQUE"
            elif robot.health < 60:
                status = "🟡 ENDOMMAGÉ"
            else:
                status = "🟢 OPÉRATIONNEL"
            
            mode_icon = "🎮" if robot.control_mode == GameMode.MANUAL else "🤖"
            
            self.stats_text.insert(tk.END, f"{mode_icon} {robot.name}\n")
            self.stats_text.insert(tk.END, f"   {status}\n")
            self.stats_text.insert(tk.END, f"   ❤️ Vie: {robot.health}/100\n")
            self.stats_text.insert(tk.END, f"   ⚡ Énergie: {robot.energy}/100\n")
            self.stats_text.insert(tk.END, f"   💪 Dégâts: {robot.damage}\n")
            self.stats_text.insert(tk.END, f"   🏃 Vitesse: {robot.speed:.1f}\n")
            
            if robot.shield_power > 0:
                self.stats_text.insert(tk.END, f"   🛡️ Bouclier: {robot.shield_power}\n")
            if robot.boost_timer > 0:
                self.stats_text.insert(tk.END, f"   ⚡ Boost: {robot.boost_timer//10}s\n")
            
            self.stats_text.insert(tk.END, f"   🏆 Victoires: {robot.wins}\n")
            self.stats_text.insert(tk.END, f"   💀 Kills: {robot.kills}\n")
            self.stats_text.insert(tk.END, f"   ⭐ XP: {robot.experience}\n\n")
        
        self.stats_text.see(tk.END)
    
    def _log_to_console(self, message: str):
        """Ajoute un message à la console avec timestamp"""
        import datetime
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.battle_console.insert(tk.END, f"[{timestamp}] {message}\n")
        self.battle_console.see(tk.END)
        
        # Limiter le nombre de lignes
        lines = int(self.battle_console.index('end-1c').split('.')[0])
        if lines > 100:
            self.battle_console.delete(1.0, f"{lines-50}.0")
    
    def create_robot(self):
        """Crée un nouveau robot avec interface améliorée"""
        create_window = tk.Toplevel(self.root)
        create_window.title("➕ NOUVEAU ROBOT")
        create_window.geometry("400x600")
        create_window.configure(bg='#000011')
        
        tk.Label(create_window, text="🤖 CRÉATEUR DE ROBOT",
                font=('Arial', 16, 'bold'), fg='#00ffaa', bg='#000011').pack(pady=10)
        
        # Variables
        name_var = tk.StringVar(value=f"Robot{len(self.robots)+1}")
        color_var = tk.StringVar(value="#ff0000")
        
        # Nom
        tk.Label(create_window, text="Nom:", fg='#ffffff', bg='#000011').pack()
        tk.Entry(create_window, textvariable=name_var, bg='#003344', fg='#ffffff').pack(pady=5)
        
        # Couleur
        tk.Label(create_window, text="Couleur:", fg='#ffffff', bg='#000011').pack(pady=(10,5))
        color_frame = tk.Frame(create_window, bg='#000011')
        color_frame.pack()
        
        colors = ["#ff0000", "#00ff00", "#0000ff", "#ffff00", "#ff00ff", 
                 "#00ffff", "#ff8800", "#8800ff", "#ffffff", "#ff0088"]
        
        for i, color in enumerate(colors):
            row, col = i // 5, i % 5
            tk.Button(color_frame, bg=color, width=4, height=2,
                     command=lambda c=color: color_var.set(c)).grid(row=row, column=col, padx=2, pady=2)
        
        # Stats
        tk.Label(create_window, text="Statistiques:", fg='#ffffff', bg='#000011').pack(pady=(20,5))
        
        stats_frame = tk.Frame(create_window, bg='#001122', relief=tk.RAISED, bd=2)
        stats_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Variables de stats
        health_var = tk.IntVar(value=100)
        damage_var = tk.IntVar(value=25)
        speed_var = tk.DoubleVar(value=3.0)
        armor_var = tk.IntVar(value=5)
        
        stats_data = [
            ("Vie", health_var, 50, 150),
            ("Dégâts", damage_var, 10, 50),
            ("Vitesse", speed_var, 1, 6),
            ("Armure", armor_var, 0, 20)
        ]
        
        for label, var, min_val, max_val in stats_data:
            frame = tk.Frame(stats_frame, bg='#001122')
            frame.pack(fill=tk.X, padx=5, pady=2)
            
            tk.Label(frame, text=f"{label}:", fg='#ffffff', bg='#001122', width=8).pack(side=tk.LEFT)
            
            if isinstance(var, tk.DoubleVar):
                scale = tk.Scale(frame, variable=var, from_=min_val, to=max_val, 
                               resolution=0.1, orient=tk.HORIZONTAL,
                               bg='#003344', fg='#ffffff', troughcolor='#001122')
            else:
                scale = tk.Scale(frame, variable=var, from_=min_val, to=max_val,
                               orient=tk.HORIZONTAL,
                               bg='#003344', fg='#ffffff', troughcolor='#001122')
            
            scale.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        # Boutons
        button_frame = tk.Frame(create_window, bg='#000011')
        button_frame.pack(pady=20)
        
        def create_robot_action():
            name = name_var.get()
            if not name.strip():
                messagebox.showerror("Erreur", "Le nom ne peut pas être vide!")
                return
            
            # Créer le robot
            x = random.randint(50, self.arena_width-50)
            y = random.randint(50, self.arena_height-50)
            
            new_robot = Robot(name, color_var.get(), x, y)
            new_robot.health = health_var.get()
            new_robot.damage = damage_var.get()
            new_robot.speed = speed_var.get()
            new_robot.armor = armor_var.get()
            new_robot.control_mode = GameMode.MANUAL
            
            self.robots.append(new_robot)
            self._update_robot_list()
            self._update_stats_display()
            self._draw_enhanced_arena()
            
            self._log_to_console(f"🤖 Nouveau robot créé: {name}")
            create_window.destroy()
        
        tk.Button(button_frame, text="✅ CRÉER", command=create_robot_action,
                 bg='#00aa00', fg='#ffffff', font=('Arial', 12, 'bold')).pack(side=tk.LEFT, padx=10)
        
        tk.Button(button_frame, text="❌ ANNULER", command=create_window.destroy,
                 bg='#aa0000', fg='#ffffff', font=('Arial', 12, 'bold')).pack(side=tk.RIGHT, padx=10)
    
    def customize_robot(self):
        """Interface de personnalisation de robot"""
        if not self.selected_robot:
            messagebox.showwarning("Attention", "Sélectionnez d'abord un robot!")
            return
        
        # Utiliser la même fenêtre que create_robot mais en mode édition
        self.create_robot()  # Pour l'instant, réutilise la même interface
    
    def save_game(self):
        """Sauvegarde l'état du jeu"""
        try:
            game_data = {
                'robots': [],
                'arena_size': (self.arena_width, self.arena_height),
                'timestamp': str(datetime.datetime.now())
            }
            
            for robot in self.robots:
                robot_data = {
                    'name': robot.name,
                    'color': robot.color,
                    'position': (robot.position.x, robot.position.y),
                    'health': robot.health,
                    'energy': robot.energy,
                    'speed': robot.speed,
                    'damage': robot.damage,
                    'armor': robot.armor,
                    'wins': robot.wins,
                    'kills': robot.kills,
                    'experience': robot.experience,
                    'control_mode': robot.control_mode.value
                }
                game_data['robots'].append(robot_data)
            
            filename = f"robot_arena_save_{int(time.time())}.json"
            with open(filename, 'w') as f:
                json.dump(game_data, f, indent=2)
            
            self._log_to_console(f"💾 Jeu sauvegardé: {filename}")
            messagebox.showinfo("Succès", f"Jeu sauvegardé dans {filename}")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de sauvegarder: {e}")
    
    def reset_arena(self):
        """Remet l'arène à zéro"""
        self.stop_battle()
        
        # Restaurer les robots si on était en mode duel
        if hasattr(self, 'backup_robots'):
            self.robots = self.backup_robots
            delattr(self, 'backup_robots')
        
        # Réinitialiser tous les robots
        positions = [(100, 150), (600, 150), (100, 350), (600, 350), (350, 250)]
        for i, robot in enumerate(self.robots):
            if i < len(positions):
                robot.reset_for_battle(positions[i][0], positions[i][1])
            else:
                robot.reset_for_battle(
                    random.randint(50, self.arena_width-50),
                    random.randint(50, self.arena_height-50)
                )
        
        self._update_robot_list()
        self._draw_enhanced_arena()
        self._update_stats_display()
        self._log_to_console("🔄 Arène réinitialisée!")
    
    def stop_battle(self):
        """Arrête la bataille"""
        self.battle_running = False
        self.battle_status_label.config(text="🟢 PRÊT POUR LE COMBAT", fg='#00ffaa')
        self._log_to_console("⏹️ Bataille arrêtée")
    
    def start_tournament(self):
        """Lance un tournoi épique"""
        if len(self.robots) < 3:
            messagebox.showwarning("Attention", "Il faut au moins 3 robots pour un tournoi!")
            return
        
        self._log_to_console("🏆 DÉBUT DU GRAND TOURNOI!")
        self._log_to_console("⚔️ Que le meilleur gagne!")
        
        # Implémentation simplifiée pour l'instant
        messagebox.showinfo("Tournoi", "Fonctionnalité en développement!\nUtilisez le mode Duel pour l'instant.")
    
    def run(self):
        """Lance l'application"""
        # Initialisation
        self._draw_arena_background()
        self._draw_enhanced_arena()
        self._update_all_displays()
        
        # Message de bienvenue amélioré
        welcome_msg = """🚀 BIENVENUE DANS L'ARÈNE INTERACTIVE! 🚀

🎮 NOUVEAU: CONTRÔLE DIRECT!
• Sélectionnez le robot JOUEUR (vert)
• Utilisez WASD pour bouger
• ESPACE pour tirer
• Q pour bouclier, E pour boost
• Clic gauche: déplacer vers position
• Clic droit: tirer vers position

⚔️ MODES DE JEU:
• Bataille Épique: Combat avec tous les robots
• Duel: Combat 1v1 personnalisé
• Mode Libre: Contrôle total

✨ NOUVELLES FONCTIONNALITÉS:
• Graphismes améliorés avec effets
• Boucliers et boosts
• Interface temps réel
• Contrôles intuitifs

🎯 PRÊT POUR L'ACTION!"""
        
        self._log_to_console(welcome_msg)
        
        # Démarrer la boucle principale
        self.root.mainloop()

if __name__ == "__main__":
    try:
        arena = RobotCombatArena()
        arena.run()
    except Exception as e:
        print(f"Erreur: {e}")
        import traceback
        traceback.print_exc()
