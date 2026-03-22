#!/usr/bin/env node

/**
 * TWITTER VIP MONITORING - ALTERNATIVES RÉELLEMENT GRATUITES
 * Solutions de contournement pour surveillance tech leaders
 */

const https = require('https');
const fs = require('fs').promises;

const CONFIG = {
    // Services RSS Twitter alternatifs
    rssServices: [
        {
            name: 'TwitRSS.me',
            baseUrl: 'https://twitrss.me/twitter_user_to_rss/?user=',
            test: 'elonmusk'
        },
        {
            name: 'RSS-Bridge Twitter',
            baseUrl: 'https://rss-bridge.org/bridge01/?action=display&bridge=Twitter&context=By+username&u=',
            test: 'sama'
        }
    ],
    
    // Sources alternatives pour tech leaders
    alternateSources: {
        // Blogs officiels avec RSS
        blogs: [
            {
                name: 'OpenAI Blog',
                url: 'https://openai.com/blog/rss/',
                description: 'Nouvelles officielles OpenAI'
            },
            {
                name: 'Anthropic Blog', 
                url: 'https://www.anthropic.com/news',
                description: 'Nouvelles Anthropic (pas de RSS direct)'
            },
            {
                name: 'DeepMind Blog',
                url: 'https://deepmind.google/discover/blog/',
                description: 'Google DeepMind research'
            }
        ],
        
        // GitHub des dev leaders
        github: [
            {
                name: 'Andrej Karpathy',
                username: 'karpathy',
                url: 'https://github.com/karpathy.atom',
                description: 'Activity feed GitHub'
            },
            {
                name: 'François Chollet',
                username: 'fchollet',
                url: 'https://github.com/fchollet.atom',
                description: 'Keras creator activity'
            }
        ],
        
        // LinkedIn RSS (via tools)
        linkedin: [
            {
                name: 'Sam Altman LinkedIn',
                profile: 'sam-altman',
                description: 'Posts LinkedIn (monitoring manuel)'
            }
        ]
    },
    
    // Configuration
    timeout: 10000,
    logFile: '/tmp/twitter-alternatives.log'
};

/**
 * Log avec timestamp
 */
function log(message) {
    const timestamp = new Date().toISOString();
    const logLine = `[${timestamp}] ${message}`;
    console.log(logLine);
}

/**
 * Requête HTTP avec timeout
 */
function httpGet(url, timeout = 10000) {
    return new Promise((resolve, reject) => {
        const request = https.get(url, {
            headers: {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
            },
            timeout: timeout
        }, (response) => {
            let data = '';
            
            response.on('data', chunk => {
                data += chunk;
                // Limite pour éviter les gros téléchargements
                if (data.length > 100000) {
                    response.destroy();
                    resolve({
                        statusCode: response.statusCode,
                        data: data.substring(0, 100000),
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
        request.on('timeout', () => {
            request.destroy();
            reject(new Error('Timeout'));
        });
    });
}

/**
 * Tester un service RSS Twitter alternatif
 */
async function testRSSService(service) {
    try {
        log(`🧪 Test ${service.name}...`);
        
        const testUrl = service.baseUrl + service.test;
        const response = await httpGet(testUrl);
        
        if (response.statusCode !== 200) {
            throw new Error(`HTTP ${response.statusCode}`);
        }
        
        // Vérifier que c'est du RSS valide
        if (!response.data.includes('<?xml') && !response.data.includes('<rss')) {
            throw new Error('Pas de RSS valide trouvé');
        }
        
        // Compter les items
        const itemMatches = response.data.match(/<item>|<entry>/g);
        const itemsCount = itemMatches ? itemMatches.length : 0;
        
        log(`   ✅ ${service.name}: ${itemsCount} items RSS trouvés`);
        
        return {
            service: service.name,
            url: testUrl,
            status: 'OK',
            itemsCount: itemsCount
        };
        
    } catch (error) {
        log(`   ❌ ${service.name}: ${error.message}`);
        
        return {
            service: service.name,
            status: 'FAIL',
            error: error.message
        };
    }
}

/**
 * Tester les feeds RSS des blogs
 */
async function testBlogFeeds() {
    log('📰 Test des blogs officiels...');
    const results = [];
    
    for (const blog of CONFIG.alternateSources.blogs) {
        try {
            log(`🧪 Test ${blog.name}...`);
            
            const response = await httpGet(blog.url);
            
            if (response.statusCode === 200) {
                const hasRSS = response.data.includes('<?xml') || 
                              response.data.includes('<rss') ||
                              response.data.includes('<feed');
                              
                const itemMatches = response.data.match(/<item>|<entry>/g);
                const itemsCount = itemMatches ? itemMatches.length : 0;
                
                log(`   ✅ ${blog.name}: ${hasRSS ? 'RSS' : 'HTML'} (${itemsCount} articles)`);
                
                results.push({
                    name: blog.name,
                    url: blog.url,
                    status: 'OK',
                    hasRSS: hasRSS,
                    itemsCount: itemsCount
                });
            } else {
                log(`   ❌ ${blog.name}: HTTP ${response.statusCode}`);
                
                results.push({
                    name: blog.name,
                    status: 'FAIL',
                    error: `HTTP ${response.statusCode}`
                });
            }
            
        } catch (error) {
            log(`   ❌ ${blog.name}: ${error.message}`);
            
            results.push({
                name: blog.name,
                status: 'FAIL',
                error: error.message
            });
        }
        
        // Délai entre tests
        await new Promise(resolve => setTimeout(resolve, 2000));
    }
    
    return results;
}

/**
 * Tester les GitHub feeds
 */
async function testGitHubFeeds() {
    log('🐙 Test des GitHub activity feeds...');
    const results = [];
    
    for (const dev of CONFIG.alternateSources.github) {
        try {
            log(`🧪 Test ${dev.name} GitHub...`);
            
            const response = await httpGet(dev.url);
            
            if (response.statusCode === 200 && response.data.includes('<feed')) {
                const entryMatches = response.data.match(/<entry>/g);
                const activitiesCount = entryMatches ? entryMatches.length : 0;
                
                log(`   ✅ ${dev.name}: ${activitiesCount} activités GitHub`);
                
                results.push({
                    name: dev.name,
                    url: dev.url,
                    status: 'OK',
                    activitiesCount: activitiesCount
                });
            } else {
                log(`   ❌ ${dev.name}: Pas d'activity feed valide`);
                
                results.push({
                    name: dev.name,
                    status: 'FAIL',
                    error: 'Activity feed invalide'
                });
            }
            
        } catch (error) {
            log(`   ❌ ${dev.name}: ${error.message}`);
            
            results.push({
                name: dev.name,
                status: 'FAIL', 
                error: error.message
            });
        }
        
        // Délai entre tests
        await new Promise(resolve => setTimeout(resolve, 2000));
    }
    
    return results;
}

/**
 * Fonction principale
 */
async function main() {
    try {
        log('🚀 TEST ALTERNATIVES TWITTER GRATUITES');
        log('=====================================');
        
        // 1. Tester les services RSS Twitter alternatifs
        log('🐦 Test services RSS Twitter...');
        const rssResults = [];
        for (const service of CONFIG.rssServices) {
            const result = await testRSSService(service);
            rssResults.push(result);
            await new Promise(resolve => setTimeout(resolve, 3000));
        }
        
        // 2. Tester les blogs
        const blogResults = await testBlogFeeds();
        
        // 3. Tester GitHub feeds
        const githubResults = await testGitHubFeeds();
        
        // 4. Rapport final
        log('');
        log('📋 RAPPORT FINAL - ALTERNATIVES TWITTER');
        log('=====================================');
        
        // RSS Twitter Services
        const workingRSSServices = rssResults.filter(r => r.status === 'OK');
        log(`🐦 Services RSS Twitter: ${workingRSSServices.length}/${rssResults.length} fonctionnels`);
        workingRSSServices.forEach(service => {
            log(`   ✅ ${service.service}: ${service.itemsCount} items`);
        });
        
        // Blogs
        const workingBlogs = blogResults.filter(r => r.status === 'OK');
        log(`📰 Blogs officiels: ${workingBlogs.length}/${blogResults.length} accessibles`);
        workingBlogs.forEach(blog => {
            log(`   ✅ ${blog.name}: ${blog.hasRSS ? 'RSS' : 'HTML'} (${blog.itemsCount} articles)`);
        });
        
        // GitHub
        const workingGitHub = githubResults.filter(r => r.status === 'OK');
        log(`🐙 GitHub feeds: ${workingGitHub.length}/${githubResults.length} fonctionnels`);
        workingGitHub.forEach(gh => {
            log(`   ✅ ${gh.name}: ${gh.activitiesCount} activités`);
        });
        
        // Recommandations
        log('');
        log('💡 RECOMMANDATIONS FINALES:');
        
        if (workingRSSServices.length > 0) {
            log('✅ SOLUTION RSS TWITTER POSSIBLE');
            log('   → Utiliser les services RSS alternatifs qui fonctionnent');
            log('   → Implémenter rotation automatique des services');
        } else {
            log('❌ Aucun service RSS Twitter fiable trouvé');
        }
        
        if (workingBlogs.length > 0 || workingGitHub.length > 0) {
            log('✅ SURVEILLANCE ALTERNATIVE VIABLE');
            log('   → Combiner blogs officiels + GitHub activity');
            log('   → Moins de volume mais plus de qualité');
        }
        
        log('');
        log('🎯 STRATÉGIE RECOMMANDÉE:');
        log('1. 📰 Blogs officiels (OpenAI, DeepMind) pour annonces importantes');
        log('2. 🐙 GitHub activity pour activité technique des dev leaders');
        log('3. 📱 Listes Twitter manuelles pour surveillance ponctuelle');
        log('4. 💰 Si budget disponible: API Twitter ($100/mois) pour couverture complète');
        
        // Sauvegarder le rapport
        const fullReport = {
            timestamp: Date.now(),
            rssServices: rssResults,
            blogs: blogResults,
            github: githubResults,
            summary: {
                workingRSSServices: workingRSSServices.length,
                workingBlogs: workingBlogs.length,
                workingGitHub: workingGitHub.length,
                totalAlternatives: workingRSSServices.length + workingBlogs.length + workingGitHub.length
            }
        };
        
        await fs.writeFile('/tmp/twitter-alternatives-report.json', JSON.stringify(fullReport, null, 2));
        log('💾 Rapport détaillé: /tmp/twitter-alternatives-report.json');
        
    } catch (error) {
        log(`💥 Erreur fatale: ${error.message}`);
        process.exit(1);
    }
}

// Exécution
if (require.main === module) {
    main();
}

module.exports = { testRSSService, testBlogFeeds, testGitHubFeeds };