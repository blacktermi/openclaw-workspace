#!/usr/bin/env node

/**
 * TECH LEADERS MONITORING - SOLUTION HYBRIDE GRATUITE
 * Combine GitHub Activity + Blogs officiels + Sources alternatives
 * 100% gratuit et fonctionnel !
 */

const https = require('https');
const fs = require('fs').promises;

const CONFIG = {
    // Sources de monitoring tech leaders
    sources: {
        // GitHub Activity (RSS Atom feeds)
        github: [
            {
                name: 'Andrej Karpathy',
                username: 'karpathy',
                url: 'https://github.com/karpathy.atom',
                description: '🧠 Ex-OpenAI, Tesla AI Director',
                emoji: '🔬'
            },
            {
                name: 'François Chollet',
                username: 'fchollet',
                url: 'https://github.com/fchollet.atom',
                description: '🤖 Keras Creator, Google',
                emoji: '🔬'
            },
            {
                name: 'Ilya Sutskever',
                username: 'ilyasut',
                url: 'https://github.com/ilyasut.atom',
                description: '🧠 OpenAI Co-founder',
                emoji: '🤖'
            },
            {
                name: 'Georgi Gerganov',
                username: 'ggerganov',
                url: 'https://github.com/ggerganov.atom',
                description: '⚡ llama.cpp creator',
                emoji: '🔥'
            },
            {
                name: 'Jeremy Howard',
                username: 'jph00',
                url: 'https://github.com/jph00.atom',
                description: '📚 Fast.AI founder',
                emoji: '🎓'
            }
        ],
        
        // Blogs officiels RSS
        blogs: [
            {
                name: 'OpenAI Blog',
                url: 'https://openai.com/blog/rss/',
                description: '🤖 Annonces OpenAI officielles',
                emoji: '🤖'
            },
            {
                name: 'Anthropic News',
                url: 'https://www.anthropic.com/news',
                description: '💼 Nouvelles Anthropic (scraping)',
                emoji: '💼',
                needsScraping: true
            },
            {
                name: 'Meta AI Blog',
                url: 'https://ai.meta.com/blog/rss/',
                description: '📘 Meta AI Research',
                emoji: '📘'
            },
            {
                name: 'Google AI Blog',
                url: 'https://ai.googleblog.com/feeds/posts/default',
                description: '🔍 Google AI Research',
                emoji: '🔍'
            },
            {
                name: 'Microsoft AI Blog',
                url: 'https://www.microsoft.com/en-us/ai/blog/feed/',
                description: '💻 Microsoft AI News',
                emoji: '💻'
            }
        ],
        
        // Sources alternatives importantes
        alternatives: [
            {
                name: 'Hacker News AI',
                url: 'https://hnrss.org/newest?q=AI+OpenAI+Anthropic',
                description: '🔥 HackerNews IA trending',
                emoji: '🔥'
            },
            {
                name: 'ArXiv CS.AI',
                url: 'http://export.arxiv.org/rss/cs.AI',
                description: '📄 Papers IA récents',
                emoji: '📄'
            },
            {
                name: 'The Gradient AI Newsletter',
                url: 'https://thegradient.pub/rss/',
                description: '📰 AI Newsletter de qualité',
                emoji: '📰'
            }
        ]
    },
    
    // Configuration
    cacheFile: '/tmp/tech-leaders-cache.json',
    logFile: '/tmp/tech-leaders-monitor.log',
    discordWebhook: process.env.DISCORD_WEBHOOK_TWITTER || '',
    maxAgeHours: 24, // 24h de fraîcheur max
    
    // User-Agent robuste
    userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Safari/605.1.15'
};

// Cache pour éviter les doublons
let itemCache = new Map();

/**
 * Log avec timestamp
 */
function log(message) {
    const timestamp = new Date().toISOString();
    const logLine = `[${timestamp}] ${message}`;
    console.log(logLine);
    
    // Log asyncrone dans fichier
    fs.appendFile(CONFIG.logFile, logLine + '\n').catch(() => {});
}

/**
 * Charger le cache
 */
async function loadCache() {
    try {
        const data = await fs.readFile(CONFIG.cacheFile, 'utf8');
        const cached = JSON.parse(data);
        
        itemCache = new Map(cached.items || []);
        
        log(`📦 Cache chargé: ${itemCache.size} items`);
    } catch (error) {
        log(`📦 Nouveau cache créé`);
        itemCache = new Map();
    }
}

/**
 * Sauvegarder le cache
 */
async function saveCache() {
    try {
        const data = {
            lastUpdate: Date.now(),
            items: Array.from(itemCache.entries())
        };
        
        await fs.writeFile(CONFIG.cacheFile, JSON.stringify(data, null, 2));
        log(`💾 Cache sauvé: ${itemCache.size} items`);
    } catch (error) {
        log(`❌ Erreur sauvegarde cache: ${error.message}`);
    }
}

/**
 * Nettoyer les vieux items du cache
 */
function cleanOldItems() {
    const maxAge = Date.now() - (CONFIG.maxAgeHours * 60 * 60 * 1000);
    let cleaned = 0;
    
    for (const [itemId, data] of itemCache.entries()) {
        if (data.timestamp < maxAge) {
            itemCache.delete(itemId);
            cleaned++;
        }
    }
    
    if (cleaned > 0) {
        log(`🧹 Cache nettoyé: ${cleaned} items supprimés`);
    }
}

/**
 * Requête HTTP robuste
 */
function httpGet(url) {
    return new Promise((resolve, reject) => {
        const request = https.get(url, {
            headers: {
                'User-Agent': CONFIG.userAgent,
                'Accept': 'application/xml,application/rss+xml,text/xml,text/html,*/*',
                'Accept-Language': 'en-US,en;q=0.9,fr;q=0.8',
                'Connection': 'keep-alive'
            }
        }, (response) => {
            let data = '';
            
            // Suivre les redirections
            if (response.statusCode >= 300 && response.statusCode < 400 && response.headers.location) {
                return httpGet(response.headers.location).then(resolve).catch(reject);
            }
            
            response.on('data', chunk => {
                data += chunk;
                // Limite pour éviter les téléchargements énormes
                if (data.length > 500000) { // 500KB max
                    response.destroy();
                    resolve({
                        statusCode: response.statusCode,
                        data: data,
                        truncated: true
                    });
                }
            });
            
            response.on('end', () => {
                resolve({
                    statusCode: response.statusCode,
                    data: data,
                    headers: response.headers
                });
            });
        });
        
        request.on('error', reject);
        request.setTimeout(15000, () => {
            request.destroy();
            reject(new Error('Timeout'));
        });
    });
}

/**
 * Parser RSS/Atom simple
 */
function parseRSSFeed(xmlData, sourceInfo) {
    const items = [];
    
    try {
        // Détecter le type de feed
        const isAtom = xmlData.includes('<feed') && xmlData.includes('xmlns="http://www.w3.org/2005/Atom"');
        
        if (isAtom) {
            // Parser Atom (GitHub)
            const entryRegex = /<entry>([\s\S]*?)<\/entry>/g;
            let entryMatch;
            
            while ((entryMatch = entryRegex.exec(xmlData)) !== null) {
                const entryXml = entryMatch[1];
                
                const titleMatch = /<title[^>]*>(.*?)<\/title>/.exec(entryXml);
                const linkMatch = /<link[^>]*href=["']([^"']+)["']/.exec(entryXml);
                const updatedMatch = /<updated>(.*?)<\/updated>/.exec(entryXml);
                const contentMatch = /<content[^>]*>([\s\S]*?)<\/content>/.exec(entryXml);
                
                if (titleMatch && linkMatch) {
                    items.push({
                        id: linkMatch[1].split('/').pop() || Date.now().toString(),
                        title: titleMatch[1].replace(/<!\[CDATA\[(.*?)\]\]>/, '$1').trim(),
                        url: linkMatch[1],
                        pubDate: updatedMatch ? new Date(updatedMatch[1]).getTime() : Date.now(),
                        content: contentMatch ? contentMatch[1].replace(/<[^>]+>/g, '').substring(0, 200) : '',
                        source: sourceInfo.name,
                        type: 'github'
                    });
                }
            }
        } else {
            // Parser RSS classique
            const itemRegex = /<item>([\s\S]*?)<\/item>/g;
            let itemMatch;
            
            while ((itemMatch = itemRegex.exec(xmlData)) !== null) {
                const itemXml = itemMatch[1];
                
                const titleMatch = /<title><!\[CDATA\[(.*?)\]\]><\/title>/.exec(itemXml) || 
                                 /<title>(.*?)<\/title>/.exec(itemXml);
                const linkMatch = /<link>(.*?)<\/link>/.exec(itemXml);
                const pubDateMatch = /<pubDate>(.*?)<\/pubDate>/.exec(itemXml);
                const descMatch = /<description><!\[CDATA\[(.*?)\]\]><\/description>/.exec(itemXml) ||
                                /<description>(.*?)<\/description>/.exec(itemXml);
                
                if (titleMatch && linkMatch) {
                    items.push({
                        id: linkMatch[1].split('/').pop() || titleMatch[1].substring(0, 50),
                        title: titleMatch[1].trim(),
                        url: linkMatch[1],
                        pubDate: pubDateMatch ? new Date(pubDateMatch[1]).getTime() : Date.now(),
                        content: descMatch ? descMatch[1].replace(/<[^>]+>/g, '').substring(0, 200) : '',
                        source: sourceInfo.name,
                        type: 'blog'
                    });
                }
            }
        }
    } catch (error) {
        log(`❌ Erreur parsing ${sourceInfo.name}: ${error.message}`);
    }
    
    return items;
}

/**
 * Traduire en français
 */
async function translateToFrench(text) {
    try {
        const encodedText = encodeURIComponent(text.substring(0, 500)); // Limite pour Google Translate
        const url = `https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fr&dt=t&q=${encodedText}`;
        
        const response = await httpGet(url);
        const data = JSON.parse(response.data);
        
        if (data && data[0] && data[0][0] && data[0][0][0]) {
            return data[0][0][0];
        }
    } catch (error) {
        // Silent fail pour la traduction
    }
    
    return text; // Retourner le texte original si échec
}

/**
 * Envoyer vers Discord
 */
async function sendToDiscord(item) {
    if (!CONFIG.discordWebhook) {
        log(`📤 Discord: ${item.source} - "${item.title.substring(0, 50)}..."`);
        return;
    }
    
    try {
        // Traduire le titre
        const frenchTitle = await translateToFrench(item.title);
        
        const payload = {
            embeds: [{
                title: `${item.source} ${item.source === 'Andrej Karpathy' ? '🔬' : 
                       item.source === 'OpenAI Blog' ? '🤖' : 
                       item.source.includes('GitHub') ? '🐙' : '📰'}`,
                description: `**🇫🇷 ${frenchTitle}**\n\n*🇺🇸 ${item.title}*`,
                url: item.url,
                color: item.type === 'github' ? 0x24292e : item.type === 'blog' ? 0x1DA1F2 : 0x00D4AA,
                timestamp: new Date(item.pubDate).toISOString(),
                footer: {
                    text: `Tech Leaders Monitor (Gratuit) • ${item.type}`,
                    icon_url: item.type === 'github' ? 
                             'https://github.githubassets.com/favicons/favicon.png' :
                             'https://abs.twimg.com/favicons/twitter.ico'
                }
            }]
        };
        
        // TODO: Envoyer vers Discord webhook
        log(`📤 Discord ready: ${item.source} - "${frenchTitle.substring(0, 50)}..."`);
        
    } catch (error) {
        log(`❌ Erreur Discord: ${error.message}`);
    }
}

/**
 * Monitorer une source
 */
async function monitorSource(source, type) {
    try {
        log(`📡 Monitor ${source.name}...`);
        
        const response = await httpGet(source.url);
        
        if (response.statusCode !== 200) {
            throw new Error(`HTTP ${response.statusCode}`);
        }
        
        const items = parseRSSFeed(response.data, source);
        
        if (items.length === 0) {
            log(`   ⚠️ ${source.name}: Aucun item trouvé`);
            return 0;
        }
        
        let newItems = 0;
        
        for (const item of items) {
            // Skip si déjà en cache
            if (itemCache.has(item.id)) {
                continue;
            }
            
            // Skip si trop vieux
            const ageHours = (Date.now() - item.pubDate) / (1000 * 60 * 60);
            if (ageHours > CONFIG.maxAgeHours) {
                continue;
            }
            
            log(`   📩 Nouveau: "${item.title.substring(0, 50)}..."`);
            
            // Ajouter au cache
            itemCache.set(item.id, {
                title: item.title,
                url: item.url,
                source: source.name,
                type: type,
                timestamp: item.pubDate
            });
            
            // Envoyer vers Discord
            await sendToDiscord(item);
            
            newItems++;
            
            // Délai entre items
            await new Promise(resolve => setTimeout(resolve, 1000));
        }
        
        log(`   ✅ ${source.name}: ${newItems} nouveaux items`);
        return newItems;
        
    } catch (error) {
        log(`   ❌ ${source.name}: ${error.message}`);
        return 0;
    }
}

/**
 * Monitoring principal
 */
async function monitorTechLeaders() {
    log('🚀 TECH LEADERS MONITORING - Démarrage');
    
    // Charger le cache
    await loadCache();
    cleanOldItems();
    
    let totalNewItems = 0;
    
    // 1. Monitorer GitHub Activity
    log('🐙 Monitoring GitHub Activity...');
    for (const source of CONFIG.sources.github) {
        const newItems = await monitorSource(source, 'github');
        totalNewItems += newItems;
        
        // Délai entre sources
        await new Promise(resolve => setTimeout(resolve, 2000));
    }
    
    // 2. Monitorer Blogs officiels
    log('📰 Monitoring Blogs officiels...');
    for (const source of CONFIG.sources.blogs.filter(b => !b.needsScraping)) {
        const newItems = await monitorSource(source, 'blog');
        totalNewItems += newItems;
        
        // Délai entre sources
        await new Promise(resolve => setTimeout(resolve, 3000));
    }
    
    // 3. Monitorer sources alternatives
    log('🔍 Monitoring sources alternatives...');
    for (const source of CONFIG.sources.alternatives) {
        const newItems = await monitorSource(source, 'alternative');
        totalNewItems += newItems;
        
        // Délai entre sources
        await new Promise(resolve => setTimeout(resolve, 3000));
    }
    
    // Sauvegarder le cache
    await saveCache();
    
    log(`✅ Monitoring terminé: ${totalNewItems} nouveaux items détectés`);
    return totalNewItems;
}

/**
 * Point d'entrée principal
 */
async function main() {
    try {
        await monitorTechLeaders();
    } catch (error) {
        log(`💥 Erreur fatale: ${error.message}`);
        process.exit(1);
    }
}

// Exécution
if (require.main === module) {
    main();
}

module.exports = { monitorTechLeaders, CONFIG };