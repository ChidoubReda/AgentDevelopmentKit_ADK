# 🎬 AI Film Production Studio

**Système Multi-Agents pour la Pré-Production Cinématographique**

Un système intelligent complet utilisant Google ADK pour gérer tous les aspects de la pré-production d'un film : analyse de script, casting, repérage de lieux, gestion du budget, planification du tournage et conformité légale.

---

## 📋 Description du Scénario

Le **Film Production Studio** est un système multi-agents qui assiste les réalisateurs et producteurs dans la planification complète de leurs projets cinématographiques. Le système coordonne 6 agents spécialisés qui travaillent ensemble pour créer un plan de production complet, optimisé et conforme.

**Cas d'usage** : Un réalisateur décrit son projet (genre, nombre d'acteurs, budget, lieux). Le système analyse les besoins, suggère des acteurs adaptés, trouve des lieux de tournage, calcule les coûts, optimise le planning et valide tous les contrats.

---

## 🏗️ Architecture du Système

### Agents Spécialisés (6)

| Agent | Modèle | Responsabilités |
|-------|--------|----------------|
| **📝 ScriptAnalyst** | Gemini-2.5-Flash | Analyse de script, extraction de personnages/scènes/lieux, estimation de complexité |
| **🎭 CastingAgent** | Ollama qwen2.5:1.5b | Matching acteurs-rôles basé sur catalogue, âge, spécialité |
| **📍 LocationScout** | Gemini-2.5-Flash | Recherche de lieux via Google Maps API, vérification météo |
| **💰 BudgetManager** | Ollama llama3.2:1b | Calcul des coûts, conversion de devises, optimisation budgétaire |
| **📅 ScheduleOptimizer** | Gemini-2.5-Flash | Planification optimisée du tournage, contraintes multiples |
| **⚖️ LegalCompliance** | Ollama qwen2.5:7b | Validation contrats (emails, téléphones, IBAN), permis |

### Workflow d'Orchestration

```
1. SÉQUENTIEL  : Analyse du script (ScriptAnalyst)
                      ↓
2. PARALLÈLE   : Casting (CastingAgent) ∥ Repérage (LocationScout)
                      ↓
3. SÉQUENTIEL  : Budget → Planning → Validation légale
   (BudgetManager → ScheduleOptimizer → LegalCompliance)
```

### Miniaturisation des Modèles

**Stratégie d'optimisation** :
- **Gemini-2.5-Flash** (3/6 agents) : Tâches complexes nécessitant raisonnement avancé
- **Ollama local** (3/6 agents) : Tâches rapides et simples (lookups, calculs)
  
**Gains attendus** :
- 💰 **50% de réduction** des coûts API (Ollama = gratuit, local)
- ⚡ **2-3x plus rapide** (pas de latence réseau pour Ollama)

---

## 🧠 Gestion de la Mémoire (3 Niveaux)

### 1. Session Memory (Native ADK)
- Contexte du projet en cours
- Informations temporaires de la conversation

### 2. User Memory (`memory/user_memory.py`)
- **Persistance** : JSON par utilisateur
- **Contenu** :
  - Préférences (acteurs favoris, lieux préférés, budget typique)
  - Historique des projets précédents
  - Spécialité de genre

### 3. App Memory (`memory/app_memory.py`)
- **Catalogues globaux** :
  - `actors_catalog.json` : Base de données d'acteurs (8 acteurs avec âge, spécialité, tarif)
  - `locations_catalog.json` : Lieux de tournage connus
  - `budget_templates.json` : Templates de coûts par genre/échelle

---

## 🛠️ Outils (Tools)

### 1. **Google Maps API** (Externe) - `tools/maps_api.py`
- **Fonction** : `search_filming_location()` - Recherche de lieux
- **Fonction** : `get_weather_forecast()` - Prévisions météo
- **API** : Google Maps Geocoding + Places
- **Fallback** : Données mock si API key non configurée

### 2. **Validators** (Interne - Réutilisé de TP1) - `tools/validators.py`
- **Fonction** : `validate_email()` - Validation regex email
- **Fonction** : `validate_phone()` - Validation regex téléphone
- **Fonction** : `validate_iban()` - Validation regex IBAN
- **Origine** : Code du TP1 sur les regex

### 3. **Budget Calculator** (Custom) - `tools/budget_calculator.py`
- **Fonction** : `calculate_production_cost()` - Estimation coûts totaux
- **Fonction** : `convert_currency()` - Conversion de devises (USD/EUR/GBP/CAD/AUD)
- **Fonction** : `estimate_budget_from_target()` - Calculate inverse (budget → ressources)

---

## 📊 Observabilité (Callbacks)

### 1. Agent Monitor (`callbacks/agent_monitor.py`)
- **Callback Agent** : Logs start/end/erreur de chaque agent
- **Métriques** : Temps d'exécution, taux de succès, statistiques

### 2. LLM Monitor (`callbacks/llm_monitor.py`)
- **Callback LLM** : Tracking des tokens (prompt/completion)
- **Métriques** : Coût estimé par modèle, total tokens utilisés

### 3. Tool Monitor (`callbacks/tool_monitor.py`)
- **Callback Tool** : Logs des appels d'outils avec paramètres
- **Métriques** : Temps d'exécution, taux de succès, erreurs

---

## 🚀 Installation et Lancement

### Prérequis
- Python 3.10+
- Ollama installé localement avec models: `qwen2.5:1.5b-instruct`, `llama3.2:1b`, `qwen2.5:7b-instruct`
- Clé API Gemini (https://aistudio.google.com/apikey)
- _(Optionnel)_ Google Maps API key pour vraies données

### Installation

```bash
cd film_studio

# Installer les dépendances
pip install -r requirements.txt

# Configurer les clés API dans .env
# Éditer le fichier .env et ajouter :
# GOOGLE_API_KEY=votre_clé_gemini
# GOOGLE_MAPS_API_KEY=votre_clé_maps (optionnel)
```

### Lancement

```bash
# Interface ligne de commande
adk run film_studio

# Interface Web (recommandé pour démo)
adk web --port 8000
# Puis ouvrir http://localhost:8000
```

### Exemple d'utilisation

```
Utilisateur : "Je veux faire une comédie romantique avec 2 acteurs principaux, 
              décor à Paris, budget de 500 000$, tournage de 30 jours."

Le système va :
1. ✅ Analyser le script/concept
2. ✅ Suggérer des acteurs (Emma Laurent, Lucas Moreau)
3. ✅ Trouver des lieux à Paris (Tour Eiffel, Montmartre, Jardin du Luxembourg...)
4. ✅ Calculer le budget détaillé (~$510K)
5. ✅ Créer un planning de tournage optimisé
6. ✅ Valider les informations légales et permis
```

---

## 🧪 Évaluation

### Tests Automatisés

```bash
# Lancer les tests d'évaluation avec le golden dataset
adk eval film_studio tests/test_golden_set.evalset.json
```

### Scénarios de Test (Golden Dataset)

1. **Romantic Comedy Paris** : 2 acteurs, Paris, $500K, 30 jours
2. **Sci-Fi Short Film** : 3 acteurs, urbain, $100K, 14 jours  
3. **Drama Medium Budget** : 4 acteurs, mixte, $750K, 40 jours

### Critères de Succès
- ✅ Tous les 6 agents s'exécutent sans erreur
- ✅ Budget dans la fourchette ±10%
- ✅ Nombre de jours de tournage respect ou ±2 jours
- ✅ Lieux correspondent à la ville/type demandé
- ✅ Acteurs appropriés au genre
- ✅ Validations légales passent

---

## 📁 Structure du Projet

```
film_studio/
├── agent.py                      # Agent coordinateur principal
├── agents/                       # Agents spécialisés
│   ├── script_analyst.py
│   ├── casting_agent.py
│   ├── location_scout.py
│   ├── budget_manager.py
│   ├── schedule_optimizer.py
│   └── legal_compliance.py
├── tools/                        # Outils (3+)
│   ├── maps_api.py              # Google Maps (externe)
│   ├── validators.py            # Regex TP1 (interne)
│   └── budget_calculator.py     # Budget (custom)
├── memory/                       # Gestion mémoire
│   ├── user_memory.py           # Préférences utilisateur
│   └── app_memory.py            # Catalogues globaux
├── callbacks/                    # Observabilité
│   ├── agent_monitor.py
│   ├── llm_monitor.py
│   └── tool_monitor.py
├── data/                         # Données (catalogues JSON)
│   ├── actors_catalog.json
│   ├── locations_catalog.json
│   └── budget_templates.json
├── tests/                        # Tests d'évaluation
│   ├── test_golden_set.evalset.json
│   └── test_agents.py
├── .env                          # Clés API
├── requirements.txt
└── README.md                     # Ce fichier
```

---

## 🎯 Respect du Cahier des Charges

| Exigence | Implémentation | ✓ |
|----------|----------------|---|
| **Architecture Multi-Agents** | 6 agents spécialisés + coordinateur | ✅ |
| **5+ Sous-agents** | ScriptAnalyst, Casting, LocationScout, BudgetManager, ScheduleOptimizer, LegalCompliance | ✅ |
| **Workflows** | Sequential + Parallel (Casting∥LocationScout) | ✅ |
| **Variabilité Modèles** | 3 Gemini + 3 Ollama (miniaturisation) | ✅ |
| **Session Memory** | Native ADK Session/State | ✅ |
| **User Memory** | JSON persistence (`user_memory.py`) | ✅ |
| **App Memory** | Catalogues JSON (`app_memory.py`) | ✅ |
| **Tool Externe** | Google Maps API | ✅ |
| **Tool Interne (TP1)** | Validators (email/phone/IBAN regex) | ✅ |
| **Tool Custom** | Budget Calculator + Currency | ✅ |
| **Callback Agent** | Agent lifecycle monitor | ✅ |
| **Callback LLM** | Token usage tracking | ✅ |
| **Callback Tool** | Tool execution monitor | ✅ |
| **Évaluation** | Golden dataset avec 3 scénarios | ✅ |

---

## 💡 Originalité & Innovation

1. **Domaine Créatif** : Production cinématographique (vs typique booking/support)
2. **Workflows Réalistes** : Parallélisation casting+location (gain de temps)
3. **Miniaturisation Intelligente** : 50% Ollama pour tâches simples = économies
4. **Données Riches** : Catalogues réalistes d'acteurs, lieux, templates budgétaires
5. **Fallback Gracieux** : Mock data si APIs non configurées (démo sans clés)

---

## 📚 Documentation ADK

- **Docs** : https://google.github.io/adk-docs/
- **Samples** : https://github.com/google/adk-samples
- **GitHub** : https://github.com/google/adk-python

---

## 👨‍💻 Auteur

Projet TP4 - NLP & Agentic AI  
UniCA - 5IIR  
Framework: Google ADK Python

---

## 📝 Licence

Projet éducatif - TP4
