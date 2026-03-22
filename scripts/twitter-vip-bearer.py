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
import re
from dotenv import load_dotenv
import urllib.parse

# Charge les variables d'environnement
load_dotenv()

# Configuration
TWITTER_CHANNEL_ID = "1485055321889177823"
WORKSPACE = "/Users/macbookpro/.openclaw/workspace"
CACHE_FILE = f"{WORKSPACE}/cache/twitter-vip-bearer-cache.json"

# Traducteur
translator = GoogleTranslator(source='auto', target='fr')

# 🔥 VIPs Tech & IA à surveiller (usernames)
TWITTER_VIP_ACCOUNTS = {
    # IA & OpenAI
    "sama": "Sam Altman (OpenAI CEO)",
    "karpathy": "Andrej Karpathy",
    
    # Meta AI & Research  
    "ylecun": "Yann LeCun (Meta AI)",
    "fchollet": "François Chollet (Google/Keras)",
    
    # Tech Leaders
    "elonmusk": "Elon Musk 🔥",
    "sundarpichai": "Sundar Pichai (Google CEO)",
    
    # NVIDIA AI
    "JenHsunHuang": "Jensen Huang (NVIDIA CEO)",
    
    # AI Research
    "emollick": "Ethan Mollick (AI research)",
    
    # Comptes officiels  
    "OpenAI": "OpenAI (officiel)",
    "AnthropicAI": "Anthropic (officiel)",
    "GoogleAI": "Google AI (officiel)",
    
    # Entrepreneurs Tech
    "pmarca": "Marc Andreessen (a16z)",
    "balajis": "Balaji Srinivasan"
}

def get_bearer_token():
    """Récupère et nettoie le Bearer Token"""
    token = os.getenv('TWITTER_BEARER_TOKEN')
    if token:
        # Décode les caractères URL encodés
        token = urllib.parse.unquote(token)
    return token

def translate_tweet(text):
    """Traduit un tweet en français"""
    if not text or len(text.strip()) == 0:
        return text
    
    # Si déjà en français probable
    french_indicators = ['le ', 'la ', 'les ', 'de ', 'et ', 'un ', 'une ', 'est ', 'sont ', 'avec ']
    if any(indicator in text.lower() for indicator in french_indicators):
        return text
    
    try:
        # Nettoie le texte pour la traduction
        clean_text = re.sub(r'https?://\S+', '[lien]', text)
        clean_text = re.sub(r'@\w+', '[mention]', clean_text)
        clean_text = re.sub(r'#\w+', '[hashtag]', clean_text)
        
        # Limite la longueur
        if len(clean_text) > 280:
            clean_text = clean_text[:280] + "..."
        
        translated = translator.translate(clean_text)
        
        # Restaure les éléments originaux
        if translated and translated != clean_text:
            original_links = re.findall(r'https?://\S+', text)
            original_mentions = re.findall(r'@\w+', text) 
            original_hashtags = re.findall(r'#\w+', text)
            
            for link in original_links:
                translated = translated.replace('[lien]', link, 1)
            for mention in original_mentions:
                translated = translated.replace('[mention]', mention, 1)
            for hashtag in original_hashtags:
                translated = translated.replace('[hashtag]', hashtag, 1)
        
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
        return {"last_check": 0, "seen_tweets": [], "user_last_check": {}}

def save_cache(cache_data):
    """Sauvegarde le cache"""
    with open(CACHE_FILE, 'w') as f:
        json.dump(cache_data, f, indent=2, ensure_ascii=False)

def send_discord(message):
    """Envoie un message Discord"""
    try:
        # Divise en chunks si nécessaire
        max_length = 1900
        if len(message) > max_length:
            chunks = [message[i:i+max_length] for i in range(0, len(message), max_length)]
            for i, chunk in enumerate(chunks):
                if i > 0:
                    chunk = f"[...suite {i+1}]\n\n" + chunk
                subprocess.run([
                    "openclaw", "message", "send",
                    "--channel", "discord", 
                    "--target", TWITTER_CHANNEL_ID,
                    "--message", chunk
                ], check=True, capture_output=True)
                time.sleep(2)
        else:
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

def get_user_id_by_username(username, bearer_token):
    """Récupère l'ID utilisateur par username (API v2 publique)"""
    url = f"https://api.twitter.com/2/users/by/username/{username}"
    headers = {
        "Authorization": f"Bearer {bearer_token}",
        "User-Agent": "VeilleIA-Bot/1.0"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if 'data' in data:
                return data['data']['id']
        elif response.status_code == 429:
            print(f"Rate limit pour @{username}")
            time.sleep(60)  # Attendre 1 minute
        else:
            print(f"Erreur pour @{username}: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"Exception pour @{username}: {e}")
    
    return None

def get_user_tweets(user_id, username, bearer_token, max_results=10):
    """Récupère les tweets d'un utilisateur (API v2 publique)"""
    url = f"https://api.twitter.com/2/users/{user_id}/tweets"
    
    # Paramètres pour récupérer les tweets récents
    params = {
        'max_results': min(max_results, 10),  # Max 10 pour éviter rate limit
        'tweet.fields': 'created_at,public_metrics,context_annotations',
        'exclude': 'retweets,replies'  # Exclut RT et réponses
    }
    
    headers = {
        "Authorization": f"Bearer {bearer_token}",
        "User-Agent": "VeilleIA-Bot/1.0"
    }
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=15)
        
        if response.status_code == 200:
            data = response.json()
            return data.get('data', [])
        elif response.status_code == 429:
            print(f"Rate limit tweets pour @{username}")
            time.sleep(60)
            return []
        else:
            print(f"Erreur tweets pour @{username}: {response.status_code} - {response.text[:200]}")
            return []
            
    except Exception as e:
        print(f"Exception tweets pour @{username}: {e}")
        return []

def format_tweet_for_discord(tweet, username, user_description):
    """Formate un tweet pour Discord"""
    
    text = tweet.get('text', '')
    created_at = tweet.get('created_at', '')
    tweet_id = tweet.get('id', '')
    
    # Parse la date
    try:
        if created_at:
            dt = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
            formatted_date = dt.strftime('%H:%M %d/%m/%Y')
        else:
            formatted_date = "Date inconnue"
    except:
        formatted_date = created_at
    
    # Traduction
    translated_text = translate_tweet(text)
    
    # Formatage du message Discord
    message = f"🐦 **{user_description}** (@{username})\n"
    message += f"📅 {formatted_date}\n\n"
    
    # Texte avec traduction si différent
    if translated_text and translated_text != text and not any(indicator in text.lower() for indicator in ['le ', 'la ', 'de ', 'et ']):
        message += f"🇫🇷 **Traduction :**\n{translated_text}\n\n"
        message += f"🇺🇸 **Original :**\n{text}\n\n"
    else:
        message += f"💬 {text}\n\n"
    
    # Lien vers le tweet
    message += f"🔗 https://twitter.com/{username}/status/{tweet_id}"
    
    # Métriques si disponibles
    if 'public_metrics' in tweet:
        metrics = tweet['public_metrics']
        like_count = metrics.get('like_count', 0)
        retweet_count = metrics.get('retweet_count', 0)
        
        if like_count > 100:  # Affiche seulement si populaire
            message += f"\n👍 {like_count} likes"
            if retweet_count > 10:
                message += f" • 🔄 {retweet_count} RT"
    
    return message

def monitor_vip_account(username, user_description, bearer_token, cache):
    """Surveille un compte VIP spécifique"""
    new_tweets = []
    
    print(f"🔍 Surveillance @{username}...")
    
    try:
        # Récupère l'ID utilisateur
        user_id = get_user_id_by_username(username, bearer_token)
        if not user_id:
            print(f"❌ ID non trouvé pour @{username}")
            return new_tweets
        
        print(f"✅ @{username} ID: {user_id}")
        
        # Récupère les tweets récents
        tweets = get_user_tweets(user_id, username, bearer_token, max_results=5)
        
        for tweet in tweets:
            tweet_id = tweet.get('id')
            
            # Vérifie si déjà vu
            if tweet_id and tweet_id not in cache.get("seen_tweets", []):
                
                # Vérifie si le tweet est récent (< 24h)
                created_at = tweet.get('created_at', '')
                if created_at:
                    try:
                        dt = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                        if (datetime.now(dt.tzinfo) - dt).total_seconds() < 86400:  # 24h
                            message = format_tweet_for_discord(tweet, username, user_description)
                            
                            new_tweets.append({
                                'message': message,
                                'tweet_id': tweet_id,
                                'username': username,
                                'created_at': dt
                            })
                            
                            # Ajoute au cache
                            cache["seen_tweets"].append(tweet_id)
                    except:
                        pass  # Ignore les erreurs de parsing de date
        
        print(f"✅ @{username}: {len(new_tweets)} nouveaux tweets")
        
    except Exception as e:
        print(f"❌ Erreur pour @{username}: {e}")
    
    return new_tweets

def test_api_connection(bearer_token):
    """Test la connexion à l'API Twitter"""
    print("🧪 Test de l'API Twitter...")
    
    try:
        # Test avec un endpoint public simple
        url = "https://api.twitter.com/2/users/by/username/elonmusk"
        headers = {
            "Authorization": f"Bearer {bearer_token}",
            "User-Agent": "VeilleIA-Bot/1.0"
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if 'data' in data:
                send_discord(f"✅ **API TWITTER CONNECTÉE !**\n\n🧪 **Test réussi avec @elonmusk**\n📊 **ID:** {data['data']['id']}\n🚀 **Système VIP prêt !**")
                return True
        
        send_discord(f"❌ **Erreur API:** {response.status_code}\n```{response.text[:500]}```")
        return False
        
    except Exception as e:
        send_discord(f"❌ **Exception API:** {e}")
        return False

def main():
    """Fonction principale"""
    print(f"[{datetime.now()}] 🐦 Démarrage Twitter VIP BEARER...")
    
    # Récupère le Bearer Token
    bearer_token = get_bearer_token()
    if not bearer_token:
        send_discord("❌ **Bearer Token manquant** - Vérifiez le fichier .env")
        return
    
    # Test de connexion
    if not test_api_connection(bearer_token):
        return
    
    # Cache
    cache = load_cache()
    all_new_tweets = []
    
    # Message de début
    send_discord(f"🐦 **Twitter VIPs BEARER** - {datetime.now().strftime('%H:%M %d/%m')}")
    send_discord(f"👥 Surveillance de {len(TWITTER_VIP_ACCOUNTS)} comptes VIP...")
    
    # Surveille chaque VIP
    for username, description in TWITTER_VIP_ACCOUNTS.items():
        try:
            new_tweets = monitor_vip_account(username, description, bearer_token, cache)
            all_new_tweets.extend(new_tweets)
            
            # Rate limiting obligatoire
            time.sleep(3)  # 3 secondes entre chaque compte
            
        except Exception as e:
            print(f"❌ Erreur pour @{username}: {e}")
            continue
    
    # Trie par date de création
    all_new_tweets.sort(key=lambda x: x['created_at'], reverse=False)
    
    # Envoi des nouveaux tweets
    if all_new_tweets:
        send_discord(f"🔥 **{len(all_new_tweets)} nouveaux tweets VIP !**\n")
        
        for tweet_data in all_new_tweets:
            send_discord(tweet_data['message'])
            time.sleep(4)  # 4 secondes entre chaque tweet
            
    else:
        send_discord("✅ Scan terminé - Aucun nouveau tweet VIP récent")
    
    # Nettoyage du cache
    if len(cache.get("seen_tweets", [])) > 5000:
        cache["seen_tweets"] = cache["seen_tweets"][-2500:]
    
    cache["last_check"] = int(time.time())
    save_cache(cache)
    
    print(f"[{datetime.now()}] ✅ Monitoring terminé - {len(all_new_tweets)} nouveaux tweets")

if __name__ == "__main__":
    main()