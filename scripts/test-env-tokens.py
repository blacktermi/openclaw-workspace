#!/usr/bin/env python3

import os
from dotenv import load_dotenv
import subprocess

# Charge .env
load_dotenv()

TWITTER_CHANNEL_ID = "1485055321889177823"

def send_discord(message):
    """Envoie un message Discord"""
    try:
        subprocess.run([
            "openclaw", "message", "send",
            "--channel", "discord", 
            "--target", TWITTER_CHANNEL_ID,
            "--message", message
        ], check=True, capture_output=True)
        return True
    except Exception as e:
        print(f"Erreur Discord: {e}")
        return False

def test_env_loading():
    """Test le chargement des variables d'environnement"""
    
    bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
    api_key = os.getenv('TWITTER_API_KEY')
    api_secret = os.getenv('TWITTER_API_SECRET')
    access_token = os.getenv('TWITTER_ACCESS_TOKEN')
    access_secret = os.getenv('TWITTER_ACCESS_SECRET')
    
    print(f"Bearer token: {'✅ Chargé' if bearer_token else '❌ Manquant'}")
    print(f"API Key: {'✅ Chargé' if api_key else '❌ Manquant'}")
    print(f"API Secret: {'✅ Chargé' if api_secret else '❌ Manquant'}")
    print(f"Access Token: {'✅ Chargé' if access_token else '❌ Manquant'}")
    print(f"Access Secret: {'✅ Chargé' if access_secret else '❌ Manquant'}")
    
    # Montre les premiers caractères pour vérification
    if bearer_token:
        print(f"Bearer token (début): {bearer_token[:50]}...")
    if api_key:
        print(f"API Key: {api_key}")
    
    # Test Discord
    result = f"""🔧 **TEST CHARGEMENT TOKENS**

✅ Bearer Token: {'Chargé' if bearer_token else 'MANQUANT'}
✅ API Key: {'Chargé' if api_key else 'MANQUANT'} 
✅ API Secret: {'Chargé' if api_secret else 'MANQUANT'}
✅ Access Token: {'Chargé' if access_token else 'MANQUANT'}
✅ Access Secret: {'Chargé' if access_secret else 'MANQUANT'}

📋 **Bearer Token (début):** {bearer_token[:50] if bearer_token else 'N/A'}...
📋 **API Key:** {api_key if api_key else 'N/A'}

⚠️ **Le Bearer Token contient des caractères encodés (%2F, %3D)**
🔧 **Cela pourrait causer des problèmes d'authentification**"""

    send_discord(result)
    
    return all([bearer_token, api_key, api_secret, access_token, access_secret])

if __name__ == "__main__":
    test_env_loading()