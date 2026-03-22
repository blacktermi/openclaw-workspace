#!/usr/bin/env node

/**
 * TWITTER VIP MONITORING - VERSION GRATUITE
 * Alternative RSS/Nitter pour surveillance des leaders tech/IA
 * Sans API Twitter payante - Complètement gratuit
 */

const https = require('https');
const fs = require('fs').promises;
const path = require('path');

// Configuration
const CONFIG = {
    // Instance Nitter (testée et fonctionnelle)
    nitterInstance: 'nitter.poast.org',
    
    // Leaders tech/IA à surveiller (top priorité)
    vipUsers: [
        'elonmusk',      // 🔥 Elon Musk
        'sama',          // 🤖 Sam Altman (OpenAI)
        'ylecun',        // 🧠 Yann LeCun (Meta AI)
        'darioamodei',   // 💼 Dario Amodei (Anthropic)
        'karpathy',      // 🔬 Andrej Karpathy
        'ilyasut',       // 🧠 Ilya Sutskever
        'OpenAI',        // 🤖 OpenAI officiel
        'AnthropicAI',   // 🤖 Anthropic officiel
        'sundarpichai',  // 💼 Google CEO
        'satyanadella',  // 💼 Microsoft CEO
        'JenHsunHuang',  // 🎮 NVIDIA CEO
        'demishassabis', // 🧠 DeepMind CEO
        'fchollet',      // 🔬 François Chollet
        'arthurmensch', // 🇫🇷 Mistral AI CEO
        'clem',         // 🤗 Hugging Face CEO
        'pmarca',       // 💰 Marc Andreessen
        'balajis'       // 💰 Balaji Srinivasan
    ],
    
    // Fichiers de cache et données
    cacheFile: '/tmp/twitter-vip-cache.json',
    logFile: '/tmp/twitter-vip.log',
    
    // Webhook Discord
    discordWebhook: process.env.DISCORD_WEBHOOK_TWITTER || '',
    
    // Délai maximum entre checks (30 min)
    maxAgeMinutes: 30
};

// Cache pour éviter les doublons
let tweetCache = new Map();

/**
 * Log avec timestamp
 */
function log(message) {
    const timestamp = new Date().toISOString();
    const logLine = `[${timestamp}] ${message}`;
    console.log(logLine);
    
    // Écrire dans le fichier de log (async)
    fs.appendFile(CONFIG.logFile, logLine + '\n').catch(() => {});
}

/**
 * Charger le cache depuis le fichier
 */
async function loadCache() {
    try {
        const data = await fs.readFile(CONFIG.cacheFile, 'utf8');
        const cached = JSON.parse(data);
        
        // Convertir en Map
        tweetCache = new Map(cached.tweets || []);
        
        log(`Cache chargé: ${tweetCache.size} tweets`);
    } catch (error) {
        log(`Pas de cache trouvé, démarrage à vide`);
        tweetCache = new Map();
    }
}

/**
 * Sauvegarder le cache
 */
async function saveCache() {
    try {
        const data = {
            lastUpdate: Date.now(),
            tweets: Array.from(tweetCache.entries())
        };
        
        await fs.writeFile(CONFIG.cacheFile, JSON.stringify(data, null, 2));
        log(`Cache sauvé: ${tweetCache.size} tweets`);
    } catch (error) {
        log(`Erreur sauvegarde cache: ${error.message}`);
    }
}

/**
 * Nettoyer les vieux tweets du cache (> 7 jours)
 */
function cleanOldTweets() {
    const weekAgo = Date.now() - (7 * 24 * 60 * 60 * 1000);
    let cleaned = 0;
    
    for (const [tweetId, data] of tweetCache.entries()) {
        if (data.timestamp < weekAgo) {
            tweetCache.delete(tweetId);
            cleaned++;
        }
    }
    
    if (cleaned > 0) {
        log(`Nettoyage cache: ${cleaned} tweets supprimés`);
    }
}

/**
 * Requête HTTP simple (promisifiée)
 */
function httpGet(url) {
    return new Promise((resolve, reject) => {
        const request = https.get(url, {
            headers: {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
        }, (response) => {
            let data = '';
            
            response.on('data', chunk => data += chunk);
            response.on('end', () => {
                if (response.statusCode === 200) {
                    resolve(data);
                } else {
                    reject(new Error(`HTTP ${response.statusCode}: ${data}`));
                }
            });
        });
        
        request.on('error', reject);
        request.setTimeout(10000, () => {
            request.destroy();
            reject(new Error('Timeout'));
        });
    });
}

/**
 * Parser RSS basique pour extraire les tweets
 */
function parseRSSFeed(rssXml) {
    const tweets = [];
    
    // Regex pour extraire les items RSS
    const itemRegex = /<item>([\s\S]*?)<\/item>/g;
    let itemMatch;
    
    while ((itemMatch = itemRegex.exec(rssXml)) !== null) {
        const itemXml = itemMatch[1];
        
        // Extraire les données du tweet
        const titleMatch = /<title><!\[CDATA\[(.*?)\]\]><\/title>/.exec(itemXml);
        const linkMatch = /<link>(.*?)<\/link>/.exec(itemXml);
        const pubDateMatch = /<pubDate>(.*?)<\/pubDate>/.exec(itemXml);
        const descMatch = /<description><!\[CDATA\[(.*?)\]\]><\/description>/.exec(itemXml);
        
        if (titleMatch && linkMatch) {
            const tweetUrl = linkMatch[1];
            const tweetId = tweetUrl.split('/').pop().replace('#m', '');
            
            tweets.push({
                id: tweetId,
                text: titleMatch[1].trim(),
                url: tweetUrl,
                pubDate: pubDateMatch ? new Date(pubDateMatch[1]).getTime() : Date.now(),
                description: descMatch ? descMatch[1] : ''
            });
        }
    }
    
    return tweets;
}

/**
 * Traduction automatique en français (Google Translate gratuit)
 */
async function translateToFrench(text) {
    try {
        // URL de l'API Google Translate gratuite
        const encodedText = encodeURIComponent(text);
        const url = `https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fr&dt=t&q=${encodedText}`;
        
        const response = await httpGet(url);
        const data = JSON.parse(response);
        
        if (data && data[0] && data[0][0]) {
            return data[0][0][0];
        }
    } catch (error) {
        log(`Erreur traduction: ${error.message}`);
    }
    
    // Fallback: retourner le texte original
    return text;
}

/**
 * Récupérer les tweets d'un utilisateur via RSS Nitter
 */
async function fetchUserTweets(username) {
    try {
        const rssUrl = `https://${CONFIG.nitterInstance}/${username}/rss`;
        log(`Fetch RSS: ${username} (${rssUrl})`);
        
        const rssXml = await httpGet(rssUrl);
        const tweets = parseRSSFeed(rssXml);
        
        log(`${username}: ${tweets.length} tweets trouvés`);
        return tweets;
        
    } catch (error) {
        log(`Erreur ${username}: ${error.message}`);
        return [];
    }
}

/**
 * Envoyer un tweet vers Discord
 */
async function sendToDiscord(tweet, username, translatedText) {
    if (!CONFIG.discordWebhook) {
        log(`Pas de webhook Discord configuré`);
        return;
    }
    
    try {
        // Emoji selon le username
        const userEmojis = {
            elonmusk: '🔥',
            sama: '🤖',
            ylecun: '🧠',
            darioamodei: '💼',
            karpathy: '🔬',
            OpenAI: '🤖',
            AnthropicAI: '🤖'
        };
        
        const emoji = userEmojis[username] || '🐦';
        
        const payload = {
            embeds: [{
                title: `${emoji} @${username}`,
                description: `**🇫🇷 ${translatedText}**\n\n*🇺🇸 ${tweet.text}*`,
                url: tweet.url,
                color: 0x1DA1F2, // Bleu Twitter
                timestamp: new Date(tweet.pubDate).toISOString(),
                footer: {
                    text: 'Twitter VIP Monitor (Gratuit)',
                    icon_url: 'https://abs.twimg.com/favicons/twitter.ico'
                }
            }]
        };
        
        // Envoyer vers Discord (simulation pour l'instant)
        log(`📤 Discord: ${username} - "${translatedText.substring(0, 50)}..."`);
        
        // TODO: Remplacer par vraie requête HTTP vers Discord webhook
        // await httpPost(CONFIG.discordWebhook, JSON.stringify(payload));
        
    } catch (error) {
        log(`Erreur Discord: ${error.message}`);
    }
}

/**
 * Surveillance principale
 */
async function monitorVIPs() {
    log('🚀 Début surveillance VIP Twitter (gratuit)');
    
    // Charger le cache
    await loadCache();
    cleanOldTweets();
    
    let totalNewTweets = 0;
    
    // Pour chaque utilisateur VIP
    for (const username of CONFIG.vipUsers) {
        try {
            const tweets = await fetchUserTweets(username);
            
            // Traiter chaque tweet
            for (const tweet of tweets) {
                // Skip si déjà en cache
                if (tweetCache.has(tweet.id)) {
                    continue;
                }
                
                // Skip si trop vieux (> 30 min)
                const ageMinutes = (Date.now() - tweet.pubDate) / (1000 * 60);
                if (ageMinutes > CONFIG.maxAgeMinutes) {
                    continue;
                }
                
                log(`📩 Nouveau tweet: @${username} - "${tweet.text.substring(0, 50)}..."`);
                
                // Traduire en français
                const translatedText = await translateToFrench(tweet.text);
                
                // Ajouter au cache
                tweetCache.set(tweet.id, {
                    username,
                    text: tweet.text,
                    translated: translatedText,
                    url: tweet.url,
                    timestamp: tweet.pubDate
                });
                
                // Envoyer vers Discord
                await sendToDiscord(tweet, username, translatedText);
                
                totalNewTweets++;
                
                // Délai pour éviter le spam
                await new Promise(resolve => setTimeout(resolve, 1000));
            }
            
        } catch (error) {
            log(`Erreur @${username}: ${error.message}`);
        }
        
        // Délai entre utilisateurs
        await new Promise(resolve => setTimeout(resolve, 2000));
    }
    
    // Sauvegarder le cache
    await saveCache();
    
    log(`✅ Surveillance terminée: ${totalNewTweets} nouveaux tweets`);
    return totalNewTweets;
}

/**
 * Point d'entrée principal
 */
async function main() {
    try {
        await monitorVIPs();
    } catch (error) {
        log(`💥 Erreur fatale: ${error.message}`);
        process.exit(1);
    }
}

// Exécution
if (require.main === module) {
    main();
}

module.exports = { monitorVIPs, CONFIG };