# Chatbot médical avec LLM et RAG

Projet scolaire. Le chatbot répond en anglais et ne remplace pas un médecin.

## Architecture
Question → recherche (MiniLM + FAISS) → Qwen2.5-7B-Instruct → réponse avec sources → FastAPI + Ngrok

La démo utilise Qwen **sans** notre fine-tuning.

## Contenu
| Fichier | Rôle |
|---|---|
| `01_rag.ipynb` | Base de connaissances et index de recherche |
| `02_chatbot.ipynb` | Chatbot, API et page web |
| `preparer_donnees.py` | Filtrage et découpage des données |
| `03_entrainement.ipynb` | Fine-tuning QLoRA et comparaison |
| `comparaison.csv` | Réponses avant et après sur 10 questions |

## Lancer le projet (Google Colab, GPU T4)
1. `01_rag.ipynb` : importer `rag_documents.jsonl`, puis exécuter tous les blocs.
2. `02_chatbot.ipynb` : ajouter le secret `NGROK_TOKEN`, puis exécuter tous les blocs.
3. `03_entrainement.ipynb` (facultatif) : importer `GenMedGPT-5k.jsonl` et `iCliniq.jsonl`.

Les données et les modèles ne sont pas inclus dans ce dépôt.

## Résultats du fine-tuning
La perte de validation passe de 1,157 (étape 50) à 1,063 (étape 334). Sur 10 questions,
les réponses du modèle fine-tuné sont pourtant plus affirmatives et parfois fausses.
Il n'a donc pas été retenu pour la démo.

## Limites
Comparaison faite sans RAG, sur 10 questions, sans évaluation par un médecin.
Certaines données sources contiennent des erreurs.

## Références
Projet inspiré d'un dépôt GitHub de Fatima-Achbout, dont les fichiers de données ont été réutilisés.
Code préparé avec l'aide d'un assistant IA (Claude).
