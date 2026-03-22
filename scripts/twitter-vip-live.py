#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tweepy
import json
import subprocess
from datetime import datetime, timedelta
import os
import hashlib
import time
from deep_translator import GoogleTranslator
import re
from dotenv import load_dotenv

# Charge les variables d'environnement
load_dotenv()

# Configuration
TWITTER_CHANNEL_ID = "1485055321889177823"
WORKSPACE = "/Users/macbookpro/.openclaw/workspace"
CACHE_FILE = f"{WORKSPACE}/cache/twitter-vip-live-cache.json"

# Traducteur
translator = GoogleTranslator(source='auto', target='fr')

# 🔥 VIPs Tech & IA à surveiller
TWITTER_VIP_ACCOUNTS = {
    # IA & OpenAI  
    "sama": "Sam Altman (OpenAI CEO)",
    "gdb": "Greg Brockman (OpenAI CTO)",
    "ilyasut": "Ilya Sutskever (Safe Superintelligence)",
    "karpathy": "Andrej Karpathy",
    
    # Anthropic & Claude
    "darioamodei": "Dario Amodei (Anthropic CEO)",
    "daniela_amodei": "Daniela Amodei (Anthropic President)",
    
    # Meta AI & Research
    "ylecun": "Yann LeCun (Meta AI)",
    "fchollet": "François Chollet (Google/Keras)",
    
    # Google/DeepMind
    "demishassabis": "Demis Hassabis (DeepMind CEO)",
    "JeffDean": "Jeff Dean (Google AI)",
    
    # Tech Leaders
    "elonmusk": "Elon Musk 🔥",
    "sundarpichai": "Sundar Pichai (Google CEO)",
    "satyanadella": "Satya Nadella (Microsoft CEO)",
    
    # NVIDIA AI
    "JenHsunHuang": "Jensen Huang (NVIDIA CEO)",
    
    # European AI
    "arthurmensch": "Arthur Mensch (Mistral AI CEO)",
    
    # Hugging Face
    "clem": "Clément Delangue (Hugging Face CEO)",
    
    # AI Research
    "emollick": "Ethan Mollick (AI research)",
    
    # Comptes officiels
    "AnthropicAI": "Anthropic (officiel)",
    "OpenAI": "OpenAI (officiel)",
    "GoogleAI": "Google AI (officiel)",
    "MistralAI": "Mistral AI (officiel)",
    "huggingface": "Hugging Face (officiel)",
    
    # Entrepreneurs Tech
    "pmarca": "Marc Andreessen (a16z)",
    "elad": "Elad Gil (investor)",
    "balajis": "Balaji Srinivasan"
}

def setup_twitter_api():
    """Configure l'API Twitter avec les tokens"""
    try:
        # Récupère les tokens depuis les variables d'environnement
        bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
        api_key = os.getenv('TWITTER_API_KEY')
        api_secret = os.getenv('TWITTER_API_SECRET')
        access_token = os.getenv('TWITTER_ACCESS_TOKEN')
        access_secret = os.getenv('TWITTER_ACCESS_SECRET')
        
        if not all([bearer_token, api_key, api_secret, access_token, access_secret]):
            print("❌ Tokens Twitter manquants dans .env")
            return None
        
        # Configure Tweepy avec Bearer Token (v2)
        client = tweepy.Client(
            bearer_token=bearer_token,
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_secret,
            wait_on_rate_limit=True
        )
        
        print("✅ API Twitter configurée avec succès")
        return client
        
    except Exception as e:
        print(f"❌ Erreur configuration API Twitter: {e}")
        return None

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
        if len(clean_text) > 300:
            clean_text = clean_text[:300] + "..."
        
        translated = translator.translate(clean_text)
        
        # Restaure les liens/mentions dans la traduction
        if translated and translated != clean_text:
            # Remplace les placeholders par les originaux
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

def format_tweet_for_discord(tweet, username, user_description):
    """Formate un tweet pour Discord"""
    
    # Informations du tweet
    text = tweet.text or ""
    created_at = tweet.created_at
    tweet_id = tweet.id
    
    # Nettoie le texte (retire les retweets, etc.)
    if text.startswith('RT @'):
        return None  # Ignore les retweets
    
    # Traduction
    translated_text = translate_tweet(text)
    
    # Formatage du message Discord
    message = f"🐦 **{user_description}** (@{username})\n"
    message += f"📅 {created_at.strftime('%H:%M %d/%m/%Y')}\n\n"
    
    # Texte avec traduction si différent
    if translated_text and translated_text != text and not any(indicator in text.lower() for indicator in ['le ', 'la ', 'de ', 'et ']):
        message += f"🇫🇷 **Traduction :**\n{translated_text}\n\n"
        message += f"🇺🇸 **Original :**\n{text}\n\n"
    else:
        message += f"💬 {text}\n\n"
    
    # Lien vers le tweet
    message += f"🔗 https://twitter.com/{username}/status/{tweet_id}"
    
    # Métriques si disponibles
    if hasattr(tweet, 'public_metrics') and tweet.public_metrics:
        metrics = tweet.public_metrics
        if metrics.get('like_count', 0) > 100:  # Affiche seulement si populaire
            message += f"\n👍 {metrics.get('like_count', 0)} likes"
            if metrics.get('retweet_count', 0) > 10:
                message += f" • 🔄 {metrics.get('retweet_count', 0)} RT"
    
    return message

def get_user_recent_tweets(client, username, user_description, cache, max_tweets=10):
    """Récupère les tweets récents d'un utilisateur"""
    new_tweets = []
    
    try:
        # Récupère l'utilisateur
        user = client.get_user(username=username)
        if not user.data:
            print(f"❌ Utilisateur @{username} non trouvé")
            return new_tweets
        
        user_id = user.data.id
        
        # Récupère les tweets récents (dernières 24h max)
        since_time = datetime.now() - timedelta(hours=24)
        
        # Vérifie le dernier check pour cet utilisateur
        last_check = cache.get("user_last_check", {}).get(username, 0)
        if last_check > 0:
            since_time = max(since_time, datetime.fromtimestamp(last_check))
        
        # API call
        tweets = client.get_users_tweets(
            id=user_id,
            max_results=max_tweets,
            tweet_fields=['created_at', 'public_metrics', 'context_annotations'],
            start_time=since_time.isoformat()
        )
        
        if tweets.data:
            for tweet in tweets.data:
                tweet_id_str = str(tweet.id)
                
                # Vérifie si déjà vu
                if tweet_id_str not in cache.get("seen_tweets", []):
                    message = format_tweet_for_discord(tweet, username, user_description)
                    
                    if message:  # Si le tweet est valide (pas un RT par exemple)
                        new_tweets.append({
                            'message': message,
                            'tweet_id': tweet_id_str,
                            'username': username,
                            'created_at': tweet.created_at
                        })
                        
                        # Ajoute au cache
                        cache["seen_tweets"].append(tweet_id_str)
        
        # Met à jour le timestamp du dernier check pour cet utilisateur
        cache["user_last_check"][username] = int(time.time())
        
        print(f"✅ @{username}: {len(new_tweets)} nouveaux tweets")
        
    except Exception as e:
        print(f"❌ Erreur pour @{username}: {e}")
    
    return new_tweets

def monitor_twitter_vips():
    """Surveille tous les comptes VIP Twitter"""
    print(f"[{datetime.now()}] 🐦 Démarrage monitoring Twitter VIPs LIVE...")
    
    # Configuration API
    client = setup_twitter_api()
    if not client:
        send_discord("❌ **Erreur configuration API Twitter** - Vérifiez les tokens dans .env")
        return
    
    # Cache
    cache = load_cache()
    all_new_tweets = []
    
    # Message de début
    send_discord(f"🐦 **Twitter VIPs LIVE** - {datetime.now().strftime('%H:%M %d/%m')}")
    send_discord(f"👥 Surveillance de {len(TWITTER_VIP_ACCOUNTS)} comptes VIP en temps réel...")
    
    # Surveille chaque VIP
    for username, description in TWITTER_VIP_ACCOUNTS.items():
        try:
            print(f"🔍 Vérification @{username}...")
            
            new_tweets = get_user_recent_tweets(client, username, description, cache, max_tweets=5)
            all_new_tweets.extend(new_tweets)
            
            # Rate limiting
            time.sleep(int(os.getenv('TWITTER_RATE_LIMIT_DELAY', 2)))
            
        except Exception as e:
            print(f"❌ Erreur pour @{username}: {e}")
            continue
    
    # Trie par date de création
    all_new_tweets.sort(key=lambda x: x['created_at'], reverse=False)
    
    # Envoi des nouveaux tweets
    if all_new_tweets:
        send_discord(f"🔥 **{len(all_new_tweets)} nouveaux tweets VIP détectés !**\n")
        
        for tweet_data in all_new_tweets:
            send_discord(tweet_data['message'])
            time.sleep(3)  # Évite le spam Discord
            
    else:
        send_discord("✅ Scan terminé - Aucun nouveau tweet VIP depuis la dernière vérification")
    
    # Nettoyage du cache (garde les 10000 derniers)
    if len(cache.get("seen_tweets", [])) > 10000:
        cache["seen_tweets"] = cache["seen_tweets"][-5000:]
    
    cache["last_check"] = int(time.time())
    save_cache(cache)
    
    print(f"[{datetime.now()}] ✅ Monitoring terminé - {len(all_new_tweets)} nouveaux tweets")

def test_api_connection():
    """Test la connexion à l'API Twitter"""
    client = setup_twitter_api()
    if client:
        try:
            # Test avec un tweet simple
            me = client.get_me()
            send_discord(f"✅ **API Twitter connectée !**\n👤 Connecté en tant que: @{me.data.username}\n🚀 Système VIP Twitter prêt !")
            return True
        except Exception as e:
            send_discord(f"❌ **Erreur test API:** {e}")
            return False
    return False

def main():
    """Fonction principale"""
    if os.getenv('TWITTER_VIP_ENABLED') == 'true':
        # Test connexion au premier lancement
        if test_api_connection():
            monitor_twitter_vips()
    else:
        send_discord("⚠️ **Twitter VIP désactivé** - Définir TWITTER_VIP_ENABLED=true dans .env")

if __name__ == "__main__":
    main()