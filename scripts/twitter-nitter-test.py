#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import subprocess
from datetime import datetime, timedelta
import os
import hashlib
import time
from deep_translator import GoogleTranslator
from bs4 import BeautifulSoup
import re

# Configuration
TWITTER_CHANNEL_ID = "1485055321889177823"
WORKSPACE = "/Users/macbookpro/.openclaw/workspace"
CACHE_FILE = f"{WORKSPACE}/cache/twitter-nitter-cache.json"

# Traducteur
translator = GoogleTranslator(source='auto', target='fr')

# Comptes VIP prioritaires pour le test
TEST_ACCOUNTS = {
    "elonmusk": "Elon Musk",
    "sama": "Sam Altman (OpenAI CEO)",
    "ylecun": "Yann LeCun (Meta AI)",
    "karpathy": "Andrej Karpathy",
    "JenHsunHuang": "Jensen Huang (NVIDIA CEO)"
}

def translate_tweet(text):
    """Traduit un tweet en français"""
    if not text:
        return text
    
    try:
        # Nettoie le texte
        text = re.sub(r'https?://\S+', '[lien]', text)  # Remplace URLs
        text = re.sub(r'\s+', ' ', text).strip()
        
        translated = translator.translate(text)
        return translated if translated else text
    except Exception as e:
        print(f"Erreur traduction: {e}")
        return text

def load_cache():
    """Charge le cache"""
    try:
        os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
        with open(CACHE_FILE, 'r') as f:
            return json.load(f)
    except:
        return {"last_check": 0, "seen_tweets": []}

def save_cache(cache_data):
    """Sauvegarde le cache"""
    with open(CACHE_FILE, 'w') as f:
        json.dump(cache_data, f, indent=2, ensure_ascii=False)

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

def get_tweets_via_rss(username, user_description):
    """
    Tente de récupérer les tweets via RSS ou méthodes alternatives
    Note: Méthode de test - l'API Twitter reste la solution officielle
    """
    tweets = []
    
    try:
        # Option 1: RSS Twitter (souvent désactivé)
        rss_url = f"https://rss.app/feeds/_twitter/{username}.rss"
        response = requests.get(rss_url, timeout=10, headers={
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
        
        if response.status_code == 200:
            # Parse RSS basique
            content = response.text
            # Cette partie nécessiterait un parsing XML plus sophistiqué
            print(f"RSS trouvé pour @{username}")
        
    except:
        pass
    
    # Pour le test, simulation de tweets récents
    if username in ["elonmusk", "sama"]:
        mock_tweet = {
            'id': f'test_{username}_{int(time.time())}',
            'text': f'[TEST] Tweet simulé de @{username} sur l\'IA et la tech - En attente de la configuration de l\'API Twitter pour les vrais tweets. #AI #Tech',
            'created_at': datetime.now(),
            'username': username
        }
        tweets.append(mock_tweet)
    
    return tweets

def format_tweet_for_discord(tweet, user_description):
    """Formate un tweet pour Discord"""
    original_text = tweet.get('text', '')
    translated_text = translate_tweet(original_text)
    username = tweet.get('username', '')
    
    message = f"🐦 **{user_description}** (@{username})\n"
    message += f"📅 {datetime.now().strftime('%H:%M %d/%m')}\n\n"
    
    if translated_text != original_text:
        message += f"🇫🇷 **Traduction :**\n{translated_text}\n\n"
        message += f"🇺🇸 **Original :**\n{original_text}\n\n"
    else:
        message += f"💬 {original_text}\n\n"
    
    message += f"🔗 https://twitter.com/{username}"
    
    return message

def monitor_test_accounts():
    """Version test du monitoring"""
    print(f"[{datetime.now()}] Test monitoring Twitter VIPs...")
    
    cache = load_cache()
    new_tweets = []
    
    send_discord(f"🐦 **Test Twitter VIP** - {datetime.now().strftime('%H:%M %d/%m')}")
    send_discord(f"🧪 **Mode test** - {len(TEST_ACCOUNTS)} comptes VIP surveillés\n⚠️ En attente de l'API Twitter pour les vrais tweets")
    
    for username, description in TEST_ACCOUNTS.items():
        try:
            tweets = get_tweets_via_rss(username, description)
            
            for tweet in tweets:
                tweet_id = tweet.get('id')
                
                if tweet_id and tweet_id not in cache.get("seen_tweets", []):
                    message = format_tweet_for_discord(tweet, description)
                    new_tweets.append(message)
                    cache["seen_tweets"].append(tweet_id)
            
            time.sleep(1)
            
        except Exception as e:
            print(f"Erreur @{username}: {e}")
    
    # Envoi des nouveaux tweets
    for tweet_message in new_tweets:
        send_discord(tweet_message)
        time.sleep(2)
    
    if not new_tweets:
        send_discord("✅ Test terminé - En attente de la configuration API Twitter complète")
    
    cache["last_check"] = int(time.time())
    save_cache(cache)
    
    print(f"[{datetime.now()}] Test terminé - {len(new_tweets)} tweets test")

def main():
    """Fonction principale de test"""
    monitor_test_accounts()

if __name__ == "__main__":
    main()