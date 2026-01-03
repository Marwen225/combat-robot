#!/bin/bash
# 🕸️ Launcher pour Réseau de Conspiration (Linux/macOS)

echo "🕸️ RÉSEAU DE CONSPIRATION - LAUNCHER"
echo "=================================="
echo

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé!"
    echo "📦 Veuillez installer Python 3 pour jouer."
    exit 1
fi

echo "✅ Python 3 détecté: $(python3 --version)"
echo

# Menu amélioré
echo "📋 QUE VOULEZ-VOUS FAIRE ?"
echo "1. 🖥️  Jouer - VERSION GRAPHIQUE INTERACTIVE (Recommandé)"
echo "2. 💻 Jouer - Version Terminal (Classique)"
echo "3. 📺 Voir la démonstration automatique"
echo "4. 📖 Lire le README"
echo "5. 🚪 Quitter"
echo

read -p "🎯 Votre choix (1-5): " choice

case $choice in
    1)
        echo "🖥️ Lancement de la version graphique interactive..."
        echo "⚡ Interface moderne avec boutons et visualisations!"
        python3 conspiracy_network_gui.py
        ;;
    2)
        echo "💻 Lancement de la version terminal..."
        echo "📝 Interface textuelle classique"
        python3 conspiracy_network.py
        ;;
    3)
        echo "📺 Lancement de la démonstration..."
        python3 demo.py
        ;;
    4)
        echo "📖 Affichage du README..."
        if command -v less &> /dev/null; then
            less README.md
        elif command -v more &> /dev/null; then
            more README.md
        else
            cat README.md
        fi
        ;;
    5)
        echo "👋 À bientôt!"
        exit 0
        ;;
    *)
        echo "❌ Choix invalide!"
        exit 1
        ;;
esac
