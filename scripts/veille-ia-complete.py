#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import subprocess
import praw
from datetime import datetime, timedelta
import os
import hashlib
import time
import re
from deep_translator import GoogleTranslator

# Configuration
CHANNEL_ID = "1485052527568224346"
WORKSPACE = "/Users/macbookpro/.openclaw/workspace"
CACHE_FILE = f"{WORKSPACE}/cache/veille-ia-complete-cache.json"

# Initialisation du traducteur
translator = GoogleTranslator(source='auto', target='fr')

# Mots-clés IA à surveiller
AI_KEYWORDS = [
    'claude', 'anthropic', 'openai', 'gpt', 'chatgpt', 'llm', 'ai', 'artificial intelligence',
    'machine learning', 'deep learning', 'neural network', 'transformer', 'openclaw',
    'claude code', 'copilot', 'mistral', 'llama', 'gemini', 'palm', 'bard', 'midjourney',
    'stable diffusion', 'dall-e', 'whisper', 'embeddings', 'rag', 'fine-tuning',
    'artificial general intelligence', 'agi', 'alignment', 'safety', 'reasoning'
]

# Sources configurées
SOURCES_CONFIG = {
    "reddit": {
        "enabled": True,
        "subreddits": [
            "MachineLearning", "artificial", "OpenAI", "ClaudeAI", 
            "singularity", "LocalLLaMA", "ChatGPT", "ArtificialIntelligence",
            "programming", "ComputerScience"
        ]
    },
    "hackernews": {
        "enabled": True,
        "api_base": "https://hacker-news.firebaseio.com/v0"
    },
    "github": {
        "enabled": True,
        "repos": [
            "openclaw/openclaw", "anthropics/anthropic-sdk", "openai/openai-python",
            "microsoft/semantic-kernel", "langchain-ai/langchain", 
            "microsoft/autogen", "run-llama/llama_index"
        ]
    },
    "tech_sites": {
        "enabled": True,
        "rss_feeds": [
            "https://techcrunch.com/category/artificial-intelligence/feed/",
            "https://www.theverge.com/ai-artificial-intelligence/rss/index.xml"
        ]
    }
}

def translate_to_french(text, max_retries=3):
    """Traduit un texte en français avec gestion d'erreurs"""
    if not text or len(text.strip()) == 0:
        return text
    
    # Si le texte est déjà court et probablement en français, on garde
    if len(text) < 20 and any(word in text.lower() for word in ['le', 'la', 'les', 'de', 'et', 'un', 'une']):
        return text
    
    for attempt in range(max_retries):
        try:
            # Limite la longueur pour éviter les erreurs
            text_to_translate = text[:500] if len(text) > 500 else text
            translated = translator.translate(text_to_translate)
            return translated
        except Exception as e:
            print(f"Erreur traduction (tentative {attempt + 1}): {e}")
            if attempt < max_retries - 1:
                time.sleep(2)
            else:
                return f"[Trad. échouée] {text[:100]}..."
    
    return text

def load_cache():
    """Charge le cache"""
    try:
        os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
        with open(CACHE_FILE, 'r') as f:
            return json.load(f)
    except:
        return {"last_check": 0, "seen_items": [], "last_sources": {}}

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

def check_reddit():
    """Surveille Reddit pour les posts IA"""
    news = []
    
    if not SOURCES_CONFIG["reddit"]["enabled"]:
        return news
    
    try:
        # Reddit sans authentification (lecture seule)
        reddit = praw.Reddit(
            client_id="fake_client_id",
            client_secret="fake_client_secret", 
            user_agent="veille_ia_script_1.0"
        )
        
        for subreddit_name in SOURCES_CONFIG["reddit"]["subreddits"]:
            try:
                subreddit = reddit.subreddit(subreddit_name)
                
                # Top posts des dernières 24h
                for post in subreddit.hot(limit=10):
                    if is_ai_related(post.title + " " + post.selftext):
                        # Vérifie si récent (< 24h)
                        post_time = datetime.fromtimestamp(post.created_utc)
                        if (datetime.now() - post_time).total_seconds() < 86400:
                            
                            title_fr = translate_to_french(post.title)
                            
                            news.append({
                                "source": f"📱 **Reddit** r/{subreddit_name}",
                                "title": title_fr,
                                "url": f"https://reddit.com{post.permalink}",
                                "date": post_time.strftime("%H:%M %d/%m"),
                                "score": post.score
                            })
                
                time.sleep(1)  # Rate limiting
                
            except Exception as e:
                print(f"Erreur Reddit {subreddit_name}: {e}")
                continue
                
    except Exception as e:
        print(f"Erreur Reddit global: {e}")
    
    return news[:5]  # Max 5 items Reddit

def check_hackernews():
    """Surveille Hacker News"""
    news = []
    
    if not SOURCES_CONFIG["hackernews"]["enabled"]:
        return news
    
    try:
        # Récupère les top stories
        top_stories_url = f"{SOURCES_CONFIG['hackernews']['api_base']}/topstories.json"
        response = requests.get(top_stories_url, timeout=10)
        
        if response.status_code == 200:
            story_ids = response.json()[:30]  # Top 30 stories
            
            for story_id in story_ids:
                try:
                    story_url = f"{SOURCES_CONFIG['hackernews']['api_base']}/item/{story_id}.json"
                    story_response = requests.get(story_url, timeout=5)
                    
                    if story_response.status_code == 200:
                        story = story_response.json()
                        
                        if story.get('title') and is_ai_related(story['title']):
                            # Vérifie si récent
                            story_time = datetime.fromtimestamp(story.get('time', 0))
                            if (datetime.now() - story_time).total_seconds() < 86400:
                                
                                title_fr = translate_to_french(story['title'])
                                
                                news.append({
                                    "source": "🔶 **Hacker News**",
                                    "title": title_fr,
                                    "url": story.get('url', f"https://news.ycombinator.com/item?id={story_id}"),
                                    "date": story_time.strftime("%H:%M %d/%m"),
                                    "score": story.get('score', 0)
                                })
                    
                    time.sleep(0.5)  # Rate limiting
                    
                except Exception as e:
                    continue
                    
    except Exception as e:
        print(f"Erreur Hacker News: {e}")
    
    return news[:3]  # Max 3 items HN

def check_github_releases():
    """Surveille GitHub releases"""
    news = []
    
    if not SOURCES_CONFIG["github"]["enabled"]:
        return news
    
    for repo in SOURCES_CONFIG["github"]["repos"]:
        try:
            url = f"https://api.github.com/repos/{repo}/releases/latest"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                release = response.json()
                pub_date = datetime.strptime(release["published_at"], "%Y-%m-%dT%H:%M:%SZ")
                
                # Si publié dans les dernières 24h
                if (datetime.now() - pub_date).total_seconds() < 86400:
                    
                    title_fr = translate_to_french(f"Version {release['tag_name']}")
                    description_fr = translate_to_french(release.get("body", "")[:150])
                    
                    news.append({
                        "source": f"🚀 **GitHub** {repo}",
                        "title": title_fr,
                        "description": description_fr + "...",
                        "url": release["html_url"],
                        "date": pub_date.strftime("%H:%M %d/%m")
                    })
            
            time.sleep(1)
            
        except Exception as e:
            print(f"Erreur GitHub {repo}: {e}")
    
    return news

def format_news_message(news_list):
    """Formate les actualités en français pour Discord"""
    if not news_list:
        return "✅ **Scan terminé** - Aucune nouvelle IA détectée dans les dernières heures"
    
    message = f"🤖 **Veille IA Internationale** - {datetime.now().strftime('%H:%M %d/%m')}\n"
    message += f"📊 **{len(news_list)} nouvelles actualités** (traduites en français)\n\n"
    
    for item in news_list[:7]:  # Max 7 items
        message += f"{item['source']}\n"
        message += f"📰 **{item['title']}**\n"
        
        if 'description' in item and item['description']:
            message += f"💬 {item['description']}\n"
        
        if 'score' in item and item['score']:
            message += f"👍 Score: {item['score']}\n"
            
        message += f"🔗 {item['url']}\n"
        message += f"📅 {item['date']}\n\n"
    
    if len(news_list) > 7:
        message += f"➕ *{len(news_list) - 7} autres actualités en cache*\n"
    
    message += "\n🦁 *Veille automatique par Akilion*"
    
    return message

def main():
    """Fonction principale de veille complète"""
    print(f"[{datetime.now()}] Démarrage veille IA complète...")
    
    cache = load_cache()
    all_news = []
    
    # Vérifications par source
    print("Vérification Reddit...")
    reddit_news = check_reddit()
    all_news.extend(reddit_news)
    
    print("Vérification Hacker News...")
    hn_news = check_hackernews()
    all_news.extend(hn_news)
    
    print("Vérification GitHub...")
    github_news = check_github_releases()
    all_news.extend(github_news)
    
    # Filtre les doublons
    new_items = []
    for item in all_news:
        item_hash = hashlib.md5(f"{item['source']}{item['title']}".encode()).hexdigest()
        if item_hash not in cache["seen_items"]:
            new_items.append(item)
            cache["seen_items"].append(item_hash)
    
    # Limite le cache
    if len(cache["seen_items"]) > 2000:
        cache["seen_items"] = cache["seen_items"][-1000:]
    
    # Envoi sur Discord
    message = format_news_message(new_items)
    
    # Envoi en chunks si trop long
    if len(message) > 1900:  # Limite Discord ~2000 chars
        chunks = [message[i:i+1900] for i in range(0, len(message), 1900)]
        for chunk in chunks:
            send_discord(chunk)
            time.sleep(1)
    else:
        send_discord(message)
    
    # Mise à jour du cache
    cache["last_check"] = int(time.time())
    cache["last_sources"] = {
        "reddit": len(reddit_news),
        "hackernews": len(hn_news), 
        "github": len(github_news)
    }
    save_cache(cache)
    
    print(f"[{datetime.now()}] Veille terminée - {len(new_items)} nouvelles actualités")

if __name__ == "__main__":
    main()