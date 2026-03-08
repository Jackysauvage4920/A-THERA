import os
from google import genai
from dotenv import load_dotenv

# Chargement de la configuration
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ Erreur : Clé API introuvable dans le .env")
else:
    print("🚀 Initialisation du nouveau SDK AETHERA...")
    # Utilisation du nouveau client Google GenAI
    client = genai.Client(api_key=api_key)
    
    print("🧠 Connexion aux Neural Manifolds établie...")
    try:
        # Utilisation du modèle gemini-2.0-flash
        response = client.models.generate_content(
            model="gemini-2.0-flash", 
            contents="Explique l'avantage de la fermeture stochastique pour AETHERA."
        )
        print("\n--- RÉPONSE DU SYSTÈME ---")
        print(response.text)
        print("--------------------------")
    except Exception as e:
        print(f"⚠️ Alerte système : {e}")
