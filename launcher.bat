@echo off
:: 🕸️ Launcher pour Réseau de Conspiration (Windows)

title Réseau de Conspiration - Launcher
color 0F

echo.
echo 🕸️ RÉSEAU DE CONSPIRATION - LAUNCHER
echo ==================================
echo.

:: Vérifier Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python n'est pas installé ou pas dans le PATH!
    echo 📦 Veuillez installer Python 3 pour jouer.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version 2^>^&1') do set pyver=%%i
echo ✅ Python détecté: %pyver%
echo.

:: Menu amélioré
echo 📋 QUE VOULEZ-VOUS FAIRE ?
echo 1. 🖥️  Jouer - VERSION GRAPHIQUE INTERACTIVE (Recommandé)
echo 2. 💻 Jouer - Version Terminal (Classique)
echo 3. 📺 Voir la démonstration automatique
echo 4. 📖 Lire le README
echo 5. 🚪 Quitter
echo.

set /p choice=🎯 Votre choix (1-5): 

if "%choice%"=="1" (
    echo 🖥️ Lancement de la version graphique interactive...
    echo ⚡ Interface moderne avec boutons et visualisations!
    python conspiracy_network_gui.py
    goto end
)

if "%choice%"=="2" (
    echo 💻 Lancement de la version terminal...
    echo 📝 Interface textuelle classique
    python conspiracy_network.py
    goto end
)

if "%choice%"=="3" (
    echo 📺 Lancement de la démonstration...
    python demo.py
    goto end
)

if "%choice%"=="4" (
    echo 📖 Affichage du README...
    type README.md
    pause
    goto end
)

if "%choice%"=="5" (
    echo 👋 À bientôt!
    goto end
)

echo ❌ Choix invalide!
pause

:end
