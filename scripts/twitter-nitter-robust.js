#!/usr/bin/env node

/**
 * TWITTER VIP MONITORING - VERSION ROBUSTE
 * Multi-instances Nitter avec fallbacks automatiques
 * Test de santé des instances + rotation intelligente
 */

const https = require('https');
const fs = require('fs').promises;

const CONFIG = {
    // Instances Nitter testées (ordre de priorité)
    nitterInstances: [
        'nitter.net',
        'nitter.it',
        'nitter.eu',
        'nitter.fdn.fr',
        'nitter.hu',
        'nitter.42l.fr',
        'nitter.pussthecat.org',
        'nitter.tiekoetter.com',
        'nitter.spaceint.fr'
    ],
    
    // VIPs prioritaires (test limité)
    testUsers: ['elonmusk', 'sama', 'ylecun'],
    
    // Configuration
    timeout: 8000,
    maxRetries: 3,
    logFile: '/tmp/nitter-test.log'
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
 * Test HTTP avec timeout
 */
function httpTest(url, timeout = 8000) {
    return new Promise((resolve, reject) => {
        const request = https.get(url, {
            headers: {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Connection': 'keep-alive'
            },
            timeout: timeout
        }, (response) => {
            let data = '';
            
            response.on('data', chunk => {
                data += chunk;
                // Limite pour éviter de charger des pages énormes
                if (data.length > 50000) {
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
        request.on('timeout', () => {
            request.destroy();
            reject(new Error('Timeout'));
        });
    });
}

/**
 * Tester si une instance Nitter fonctionne
 */
async function testNitterInstance(instance) {
    try {
        log(`🧪 Test instance: ${instance}`);
        
        // Test 1: Page d'accueil
        const homeUrl = `https://${instance}`;
        const homeResponse = await httpTest(homeUrl, 5000);
        
        if (homeResponse.statusCode !== 200) {
            throw new Error(`Homepage HTTP ${homeResponse.statusCode}`);
        }
        
        // Vérifier si c'est vraiment Nitter (pas une page d'erreur)
        if (!homeResponse.data.includes('nitter') && !homeResponse.data.includes('Twitter')) {
            throw new Error('Page ne semble pas être Nitter');
        }
        
        // Test 2: RSS feed d'un utilisateur simple
        const rssUrl = `https://${instance}/elonmusk/rss`;
        const rssResponse = await httpTest(rssUrl, 8000);
        
        if (rssResponse.statusCode !== 200) {
            throw new Error(`RSS HTTP ${rssResponse.statusCode}`);
        }
        
        // Vérifier que c'est du XML valide avec des tweets
        if (!rssResponse.data.includes('<?xml') || !rssResponse.data.includes('<item>')) {
            throw new Error('RSS invalide ou vide');
        }
        
        // Compter le nombre de tweets dans le RSS
        const itemMatches = rssResponse.data.match(/<item>/g);
        const tweetsCount = itemMatches ? itemMatches.length : 0;
        
        log(`✅ ${instance} OK (${tweetsCount} tweets trouvés)`);
        
        return {
            instance: instance,
            status: 'OK',
            tweetsCount: tweetsCount,
            responseTime: Date.now()
        };
        
    } catch (error) {
        log(`❌ ${instance} FAIL: ${error.message}`);
        
        return {
            instance: instance,
            status: 'FAIL',
            error: error.message,
            responseTime: Date.now()
        };
    }
}

/**
 * Trouver les meilleures instances Nitter
 */
async function findWorkingNitterInstances() {
    log('🔍 Test de santé des instances Nitter...');
    
    const results = [];
    
    // Tester toutes les instances en parallèle (avec limite)
    const testPromises = CONFIG.nitterInstances.map(instance => 
        testNitterInstance(instance)
    );
    
    try {
        const allResults = await Promise.allSettled(testPromises);
        
        for (const result of allResults) {
            if (result.status === 'fulfilled') {
                results.push(result.value);
            }
        }
        
    } catch (error) {
        log(`Erreur lors des tests: ${error.message}`);
    }
    
    // Filtrer les instances qui marchent
    const workingInstances = results
        .filter(r => r.status === 'OK' && r.tweetsCount > 0)
        .sort((a, b) => b.tweetsCount - a.tweetsCount); // Tri par nombre de tweets
    
    log(`📊 Résultats:`);
    log(`   ✅ ${workingInstances.length} instances fonctionnelles`);
    log(`   ❌ ${results.length - workingInstances.length} instances en panne`);
    
    if (workingInstances.length > 0) {
        log(`🏆 Meilleures instances:`);
        workingInstances.slice(0, 3).forEach((inst, i) => {
            log(`   ${i+1}. ${inst.instance} (${inst.tweetsCount} tweets)`);
        });
    }
    
    return workingInstances;
}

/**
 * Test de monitoring complet avec les meilleures instances
 */
async function testVIPMonitoring(workingInstances) {
    if (workingInstances.length === 0) {
        log('❌ Aucune instance Nitter fonctionnelle trouvée');
        return false;
    }
    
    log('🎯 Test monitoring VIPs avec la meilleure instance...');
    
    const bestInstance = workingInstances[0].instance;
    let successCount = 0;
    
    for (const username of CONFIG.testUsers) {
        try {
            const rssUrl = `https://${bestInstance}/${username}/rss`;
            log(`📡 Test ${username} sur ${bestInstance}...`);
            
            const response = await httpTest(rssUrl);
            
            if (response.statusCode === 200 && response.data.includes('<item>')) {
                const itemMatches = response.data.match(/<item>/g);
                const tweetsCount = itemMatches ? itemMatches.length : 0;
                log(`   ✅ ${username}: ${tweetsCount} tweets récupérés`);
                successCount++;
            } else {
                log(`   ❌ ${username}: Pas de tweets trouvés`);
            }
            
            // Délai entre requêtes
            await new Promise(resolve => setTimeout(resolve, 2000));
            
        } catch (error) {
            log(`   ❌ ${username}: ${error.message}`);
        }
    }
    
    const successRate = (successCount / CONFIG.testUsers.length) * 100;
    log(`📈 Taux de succès: ${successRate.toFixed(1)}% (${successCount}/${CONFIG.testUsers.length})`);
    
    return successRate > 60; // Seuil de réussite : 60%
}

/**
 * Fonction principale
 */
async function main() {
    try {
        log('🚀 NITTER HEALTH CHECK - Démarrage');
        
        // 1. Trouver les instances qui fonctionnent
        const workingInstances = await findWorkingNitterInstances();
        
        // 2. Tester le monitoring VIP
        const monitoringWorks = await testVIPMonitoring(workingInstances);
        
        // 3. Résultats finaux
        log('');
        log('📋 RAPPORT FINAL:');
        
        if (workingInstances.length > 0) {
            log(`✅ ${workingInstances.length} instances Nitter disponibles`);
            log(`🎯 Instance recommandée: ${workingInstances[0].instance}`);
        } else {
            log('❌ Aucune instance Nitter fonctionnelle');
        }
        
        if (monitoringWorks) {
            log('✅ Monitoring Twitter VIP possible via Nitter');
            log('');
            log('🎉 VERDICT: Alternative gratuite VIABLE !');
            log('');
            log('📋 Prochaines étapes:');
            log('1. Configurer le monitoring avec les meilleures instances');
            log('2. Implémenter la rotation automatique des instances');
            log('3. Activer la surveillance VIP gratuite');
        } else {
            log('❌ Monitoring Twitter VIP trop instable via Nitter');
            log('');
            log('💡 RECOMMANDATIONS:');
            log('1. Explorer d\'autres alternatives RSS');
            log('2. Considérer l\'API Twitter payante ($100/mois)');
            log('3. Surveillance manuelle via listes Twitter');
        }
        
        // Sauvegarder les résultats
        const report = {
            timestamp: Date.now(),
            workingInstances: workingInstances,
            monitoringViable: monitoringWorks,
            recommendation: workingInstances.length > 0 ? workingInstances[0].instance : null
        };
        
        await fs.writeFile('/tmp/nitter-health-report.json', JSON.stringify(report, null, 2));
        log('💾 Rapport sauvé: /tmp/nitter-health-report.json');
        
    } catch (error) {
        log(`💥 Erreur fatale: ${error.message}`);
        process.exit(1);
    }
}

// Exécution
if (require.main === module) {
    main();
}

module.exports = { testNitterInstance, findWorkingNitterInstances };