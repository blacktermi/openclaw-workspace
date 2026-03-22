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

# Configuration
CHANNEL_ID = "1485052527568224346"
WORKSPACE = "/Users/macbookpro/.openclaw/workspace"
CACHE_FILE = f"{WORKSPACE}/cache/veille-ia-simple-cache.json"

# Initialisation du traducteur
translator = GoogleTranslator(source='auto', target='fr')

# Mots-clés IA à surveiller
AI_KEYWORDS = [
    'claude', 'anthropic', 'openai', 'gpt', 'chatgpt', 'llm', 'ai', 'artificial intelligence',
    'machine learning', 'deep learning', 'neural network', 'transformer', 'openclaw',
    'claude code', 'copilot', 'mistral', 'llama', 'gemini', 'midjourney',
    'stable diffusion', 'dall-e', 'whisper', 'embeddings', 'rag', 'fine-tuning'
]

def translate_to_french(text, max_retries=2):
    """Traduit un texte en français"""
    if not text or len(text.strip()) == 0:
        return text
    
    # Si déjà français probable, on garde
    if any(word in text.lower() for word in ['le', 'la', 'les', 'de', 'et', 'un', 'une', 'est', 'sont']):
        return text
    
    for attempt in range(max_retries):
        try:
            text_to_translate = text[:400] if len(text) > 400 else text
            translated = translator.translate(text_to_translate)
            return translated if translated else text
        except Exception as e:
            print(f"Erreur traduction: {e}")
            if attempt < max_retries - 1:
                time.sleep(1)
            else:
                return text
    return text

def load_cache():
    """Charge le cache"""
    try:
        os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
        with open(CACHE_FILE, 'r') as f:
            return json.load(f)
    except:
        return {"last_check": 0, "seen_items": []}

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
            "--target", CHANNEL_ID,
            "--message", message
        ], check=True, capture_output=True)
        return True
    except Exception as e:
        print(f"Erreur Discord: {e}")
        return False

def is_ai_related(text):
    """Vérifie si un texte est lié à l'IA"""
    text_lower = text.lower()
    return any(keyword.lower() in text_lower for keyword in AI_KEYWORDS)

def check_hackernews():
    """Surveille Hacker News"""
    news = []
    
    try:
        # Top stories
        response = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=10)
        
        if response.status_code == 200:
            story_ids = response.json()[:50]  # Top 50
            
            for story_id in story_ids[:20]:  # Limite à 20 pour éviter le rate limiting
                try:
                    story_response = requests.get(
                        f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json", 
                        timeout=5
                    )
                    
                    if story_response.status_code == 200:
                        story = story_response.json()
                        
                        if story.get('title') and is_ai_related(story['title']):
                            story_time = datetime.fromtimestamp(story.get('time', 0))
                            
                            # Si récent (< 24h)
                            if (datetime.now() - story_time).total_seconds() < 86400:
                                title_fr = translate_to_french(story['title'])
                                
                                news.append({
                                    "source": "🔶 **Hacker News**",
                                    "title": title_fr,
                                    "url": story.get('url', f"https://news.ycombinator.com/item?id={story_id}"),
                                    "date": story_time.strftime("%H:%M %d/%m"),
                                    "score": story.get('score', 0)
                                })
                    
                    time.sleep(0.3)  # Rate limiting
                    
                except Exception:
                    continue
                    
    except Exception as e:
        print(f"Erreur Hacker News: {e}")
    
    return news[:5]  # Max 5

def check_github():
    """Surveille GitHub releases"""
    news = []
    
    repos = [
        "openclaw/openclaw", "anthropics/anthropic-sdk", "openai/openai-python",
        "langchain-ai/langchain", "microsoft/semantic-kernel"
    ]
    
    for repo in repos:
        try:
            response = requests.get(f"https://api.github.com/repos/{repo}/releases/latest", timeout=10)
            
            if response.status_code == 200:
                release = response.json()
                pub_date = datetime.strptime(release["published_at"], "%Y-%m-%dT%H:%M:%SZ")
                
                # Si récent (< 48h)
                if (datetime.now() - pub_date).total_seconds() < 172800:
                    title_fr = translate_to_french(f"Version {release['tag_name']}")
                    
                    news.append({
                        "source": f"🚀 **GitHub** {repo}",
                        "title": title_fr,
                        "url": release["html_url"],
                        "date": pub_date.strftime("%H:%M %d/%m")
                    })
            
            time.sleep(1)
            
        except Exception as e:
            print(f"Erreur GitHub {repo}: {e}")
    
    return news

def format_message(news_list):
    """Formate le message Discord"""
    if not news_list:
        return "✅ **Scan terminé** - Aucune nouvelle IA détectée"
    
    message = f"🤖 **Veille IA** - {datetime.now().strftime('%H:%M %d/%m')}\n"
    message += f"📊 {len(news_list)} nouvelles actualités (traduites en français)\n\n"
    
    for item in news_list[:6]:
        message += f"{item['source']}\n"
        message += f"📰 **{item['title']}**\n"
        
        if 'score' in item and item['score'] > 0:
            message += f"👍 Score: {item['score']}\n"
            
        message += f"🔗 {item['url']}\n"
        message += f"📅 {item['date']}\n\n"
    
    message += "🦁 *Veille automatique*"
    return message

def main():
    """Fonction principale"""
    print(f"[{datetime.now()}] Démarrage veille IA...")
    
    cache = load_cache()
    all_news = []
    
    # Vérifications
    print("🔶 Hacker News...")
    hn_news = check_hackernews()
    all_news.extend(hn_news)
    
    print("🚀 GitHub...")
    github_news = check_github()
    all_news.extend(github_news)
    
    # Filtre les doublons
    new_items = []
    for item in all_news:
        item_hash = hashlib.md5(f"{item['title']}{item['url']}".encode()).hexdigest()
        if item_hash not in cache["seen_items"]:
            new_items.append(item)
            cache["seen_items"].append(item_hash)
    
    # Limite le cache
    if len(cache["seen_items"]) > 1000:
        cache["seen_items"] = cache["seen_items"][-500:]
    
    # Envoi Discord
    message = format_message(new_items)
    send_discord(message)
    
    # Cache
    cache["last_check"] = int(time.time())
    save_cache(cache)
    
    print(f"[{datetime.now()}] Terminé - {len(new_items)} nouvelles actualités")

if __name__ == "__main__":
    main()