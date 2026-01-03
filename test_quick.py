#!/usr/bin/env python3
"""
🧪 TEST RAPIDE - Vérification des composants
"""

import sys
import importlib

def test_component(name, description):
    """Tester un composant"""
    try:
        if name.endswith('.py'):
            module_name = name[:-3]
            importlib.import_module(module_name)
        else:
            importlib.import_module(name)
        print(f"✅ {description}")
        return True
    except Exception as e:
        print(f"❌ {description} - Erreur: {e}")
        return False

def main():
    print("🧪 TEST RAPIDE - RÉSEAU DE CONSPIRATION")
    print("=" * 50)
    
    tests = [
        ("tkinter", "Interface graphique (tkinter)"),
        ("conspiracy_network", "Version terminal"),
        ("conspiracy_network_gui", "Version graphique"),
        ("demo", "Démonstration automatique"),
    ]
    
    results = []
    for test_name, description in tests:
        results.append(test_component(test_name, description))
    
    print("\n" + "=" * 50)
    success_count = sum(results)
    total_count = len(results)
    
    if success_count == total_count:
        print(f"🎉 TOUS LES TESTS RÉUSSIS! ({success_count}/{total_count})")
        print("\n🚀 Le jeu est prêt à être lancé!")
        print("\n📋 COMMANDES DISPONIBLES:")
        print("🖥️  python3 conspiracy_network_gui.py  # Version graphique")
        print("💻 python3 conspiracy_network.py      # Version terminal")
        print("📺 python3 demo.py                    # Démonstration")
        print("🚀 ./launcher.sh                      # Launcher interactif")
    else:
        print(f"⚠️  QUELQUES PROBLÈMES DÉTECTÉS ({success_count}/{total_count})")
        if not results[0]:  # tkinter
            print("\n💡 CONSEIL: Si tkinter manque, installez-le:")
            print("   Ubuntu/Debian: sudo apt-get install python3-tk")
            print("   CentOS/RHEL: sudo yum install tkinter")
    
    print("\n🎯 Pour commencer à jouer immédiatement:")
    print("   python3 conspiracy_network_gui.py")

if __name__ == "__main__":
    main()
