#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import subprocess
from datetime import datetime, timedelta
import os
import hashlib
import time

CHANNEL_ID = "1485052527568224346"
WORKSPACE = "/Users/macbookpro/.openclaw/workspace"
CACHE_FILE = f"{WORKSPACE}/cache/veille-ia-cache.json"

# Sources de veille IA (françaises et internationales)
SOURCES = {
    "github": [
        "openclaw/openclaw",
        "anthropics/anthropic-sdk",
        "microsoft/semantic-kernel",
        "openai/openai-python"
    ],
    "rss": [
        "https://www.actuia.com/feed/",
        "https://www.journaldunet.com/rss/jdn-intelligence-artificielle.xml"
    ],
    "apis": {
        "github": "https://api.github.com",
        "hacker_news": "https://hacker-news.firebaseio.com/v0"
    }
}

def load_cache():
    """Charge le cache des dernières actualités vues"""
    try:
        os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
        with open(CACHE_FILE, 'r') as f:
            return json.load(f)
    except:
        return {"last_check": 0, "seen_items": []}

def save_cache(cache_data):
    """Sauvegarde le cache"""
    with open(CACHE_FILE, 'w') as f:
        json.dump(cache_data, f, indent=2)

def send_discord(message):
    """Envoie un message sur Discord via OpenClaw"""
    try:
        subprocess.run([
            "openclaw", "message", "send",
            "--channel", "discord", 
            "--target", CHANNEL_ID,
            "--message", message
        ], check=True, capture_output=True)
        return True
    except:
        return False

def check_github_repos():
    """Vérifie les nouveautés sur les repos GitHub"""
    news = []
    
    for repo in SOURCES["github"]:
        try:
            # Releases récentes
            url = f"{SOURCES['apis']['github']}/repos/{repo}/releases/latest"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                release = response.json()
                pub_date = datetime.strptime(release["published_at"], "%Y-%m-%dT%H:%M:%SZ")
                
                # Si publié dans les dernières 24h
                if (datetime.now() - pub_date).total_seconds() < 86400:
                    news.append({
                        "source": f"🚀 **{repo}**",
                        "title": f"Version {release['tag_name']}",
                        "description": release.get("body", "")[:200] + "...",
                        "url": release["html_url"],
                        "date": pub_date.strftime("%H:%M %d/%m")
                    })
            
            time.sleep(1)  # Rate limiting
            
        except Exception as e:
            print(f"Erreur GitHub {repo}: {e}")
    
    return news

def check_ai_keywords():
    """Recherche les mots-clés IA tendances"""
    keywords = [
        "Claude Code", "OpenClaw", "Anthropic", 
        "GPT-5", "Mistral", "Llama", "Gemini",
        "intelligence artificielle france"
    ]
    
    news = []
    
    # Ici on pourrait intégrer une API de news comme NewsAPI
    # Pour l'instant, simulation avec des checks basiques
    
    try:
        # Check site Anthropic
        response = requests.get("https://www.anthropic.com/news", timeout=10)
        if response.status_code == 200:
            if any(kw.lower() in response.text.lower() for kw in keywords):
                news.append({
                    "source": "🧠 **Anthropic**",
                    "title": "Nouvelle activité détectée",
                    "url": "https://www.anthropic.com/news",
                    "date": datetime.now().strftime("%H:%M %d/%m")
                })
    except:
        pass
    
    return news

def format_news_message(news_list):
    """Formate les actualités pour Discord"""
    if not news_list:
        return "✅ **Scan terminé** - Aucune nouvelle majeure détectée"
    
    message = f"🤖 **Veille IA** - {datetime.now().strftime('%H:%M %d/%m')}\n\n"
    
    for item in news_list[:5]:  # Max 5 items
        message += f"{item['source']}\n"
        message += f"📰 {item['title']}\n"
        if 'description' in item:
            message += f"💬 {item['description']}\n"
        if 'url' in item:
            message += f"🔗 {item['url']}\n"
        message += f"📅 {item['date']}\n\n"
    
    return message

def main():
    """Fonction principale de veille"""
    print(f"[{datetime.now()}] Démarrage veille IA...")
    
    cache = load_cache()
    all_news = []
    
    # Vérifications GitHub
    github_news = check_github_repos()
    all_news.extend(github_news)
    
    # Vérifications mots-clés IA
    ai_news = check_ai_keywords()
    all_news.extend(ai_news)
    
    # Filtre les doublons basé sur le cache
    new_items = []
    for item in all_news:
        item_hash = hashlib.md5(f"{item['source']}{item['title']}".encode()).hexdigest()
        if item_hash not in cache["seen_items"]:
            new_items.append(item)
            cache["seen_items"].append(item_hash)
    
    # Limite le cache à 1000 items
    if len(cache["seen_items"]) > 1000:
        cache["seen_items"] = cache["seen_items"][-500:]
    
    # Envoi sur Discord
    message = format_news_message(new_items)
    send_discord(message)
    
    # Mise à jour du cache
    cache["last_check"] = int(time.time())
    save_cache(cache)
    
    print(f"[{datetime.now()}] Veille terminée - {len(new_items)} nouvelles actualités")

if __name__ == "__main__":
    main()