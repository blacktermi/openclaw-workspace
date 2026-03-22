#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tweepy
import os
import subprocess
from dotenv import load_dotenv
from datetime import datetime

# Charge les variables d'environnement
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

def test_twitter_api():
    """Test simple de l'API Twitter"""
    
    print("🔧 Test de l'API Twitter...")
    
    try:
        # Récupère les tokens
        bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
        api_key = os.getenv('TWITTER_API_KEY')
        api_secret = os.getenv('TWITTER_API_SECRET')
        access_token = os.getenv('TWITTER_ACCESS_TOKEN')
        access_secret = os.getenv('TWITTER_ACCESS_SECRET')
        
        print(f"Bearer token: {'✅ Trouvé' if bearer_token else '❌ Manquant'}")
        print(f"API Key: {'✅ Trouvé' if api_key else '❌ Manquant'}")
        print(f"API Secret: {'✅ Trouvé' if api_secret else '❌ Manquant'}")
        print(f"Access Token: {'✅ Trouvé' if access_token else '❌ Manquant'}")
        print(f"Access Secret: {'✅ Trouvé' if access_secret else '❌ Manquant'}")
        
        if not all([bearer_token, api_key, api_secret, access_token, access_secret]):
            send_discord("❌ **Erreur:** Tokens Twitter manquants dans le fichier .env")
            return False
        
        # Configure Tweepy
        print("🔧 Configuration Tweepy...")
        client = tweepy.Client(
            bearer_token=bearer_token,
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_secret,
            wait_on_rate_limit=True
        )
        
        # Test de connexion
        print("🧪 Test de connexion...")
        me = client.get_me()
        
        if me and me.data:
            message = f"""🎉 **API TWITTER CONNECTÉE !**

✅ **Connexion réussie**
👤 **Compte connecté:** @{me.data.username}
📊 **ID:** {me.data.id}
📅 **Test:** {datetime.now().strftime('%H:%M %d/%m/%Y')}

🔥 **Système Twitter VIP prêt à surveiller 25 leaders tech !**

🚀 **Prochaine étape:** Surveillance automatique toutes les 30 minutes"""
            
            send_discord(message)
            print("✅ Test réussi !")
            return True
            
        else:
            send_discord("❌ **Erreur:** Impossible de récupérer les informations du compte")
            return False
            
    except tweepy.Forbidden as e:
        error_msg = f"❌ **Erreur d'autorisation Twitter:** {e}\n\n🔧 **Vérifications:**\n- Les tokens sont-ils corrects ?\n- L'app Twitter a-t-elle les bonnes permissions ?\n- Le compte développeur est-il approuvé ?"
        send_discord(error_msg)
        print(f"Erreur autorisation: {e}")
        return False
        
    except tweepy.TooManyRequests as e:
        error_msg = f"⚠️ **Rate limit atteint:** {e}\n\nRéessayer dans quelques minutes."
        send_discord(error_msg)
        print(f"Rate limit: {e}")
        return False
        
    except Exception as e:
        error_msg = f"❌ **Erreur inattendue:** {e}\n\nVérifiez la configuration des tokens Twitter."
        send_discord(error_msg)
        print(f"Erreur: {e}")
        return False

def test_sample_tweets():
    """Test avec quelques tweets de comptes publics"""
    
    print("🐦 Test récupération tweets...")
    
    try:
        # Configure l'API
        bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
        client = tweepy.Client(bearer_token=bearer_token, wait_on_rate_limit=True)
        
        # Test avec un compte public (Elon Musk)
        print("📱 Test avec @elonmusk...")
        user = client.get_user(username="elonmusk")
        
        if user and user.data:
            print(f"✅ Utilisateur trouvé: @{user.data.username}")
            
            # Récupère quelques tweets récents
            tweets = client.get_users_tweets(
                id=user.data.id,
                max_results=3,
                tweet_fields=['created_at', 'public_metrics']
            )
            
            if tweets and tweets.data:
                message = f"""🐦 **Test récupération tweets réussi !**

👤 **@{user.data.username}** 
📊 **{len(tweets.data)} tweets récents récupérés**

**Exemple de tweet récent:**
💬 {tweets.data[0].text[:100]}...
📅 {tweets.data[0].created_at}

✅ **Le système peut récupérer les tweets des VIPs !**"""
                
                send_discord(message)
                print("✅ Test tweets réussi !")
                return True
            else:
                send_discord("⚠️ **Aucun tweet trouvé** pour le test")
                return False
        else:
            send_discord("❌ **Erreur:** Impossible de trouver l'utilisateur test")
            return False
            
    except Exception as e:
        error_msg = f"❌ **Erreur test tweets:** {e}"
        send_discord(error_msg)
        print(f"Erreur test tweets: {e}")
        return False

def main():
    """Test principal"""
    send_discord(f"🧪 **DÉMARRAGE TEST API TWITTER** - {datetime.now().strftime('%H:%M %d/%m')}")
    
    # Test 1: Connexion API
    if test_twitter_api():
        print("✅ Test connexion réussi")
        
        # Test 2: Récupération de tweets
        if test_sample_tweets():
            send_discord("🎉 **TOUS LES TESTS RÉUSSIS !**\n\n🚀 Le système Twitter VIP est prêt !\nSurveillance automatique activée toutes les 30 minutes.")
        else:
            send_discord("⚠️ **Test partiel** - Connexion OK mais problème récupération tweets")
    else:
        send_discord("❌ **Tests échoués** - Vérifiez la configuration des tokens Twitter")
    
    print("🏁 Tests terminés")

if __name__ == "__main__":
    main()