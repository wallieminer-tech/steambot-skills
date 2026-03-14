/**
 * Solana Trader Bot
 * Auto-trading with Jupiter aggregator
 * 
 * ⚠️ NEVER STORE PRIVATE KEYS - always ask at runtime
 */

const Jupiter = require('./jupiter');

class SolanaTrader {
  constructor() {
    this.jupiter = new Jupiter();
    this.rules = null;
    this.wallet = null;
    this.running = false;
    this.positions = new Map();
  }

  /**
   * Load trading rules from config
   */
  loadRules(rules) {
    this.rules = rules;
    console.log(`Loaded ${rules.rules.length} trading rules`);
  }

  /**
   * Set wallet at runtime (NEVER store)
   */
  setWallet(privateKey) {
    // Wallet is only in memory, never persisted
    // In real implementation, use @solana/web3.js Keypair
    console.log('Wallet set (in memory only)');
  }

  /**
   * Start monitoring prices
   */
  async start() {
    if (this.running) {
      console.log('Bot already running');
      return;
    }
    this.running = true;
    console.log('🚀 Solana Trader started');
    this.monitor();
  }

  /**
   * Stop trading
   */
  stop() {
    this.running = false;
    console.log('🛑 Solana Trader stopped');
  }

  /**
   * Monitor prices and execute rules
   */
  async monitor() {
    while (this.running) {
      try {
        // Check each enabled rule
        for (const rule of this.rules?.rules || []) {
          if (!rule.enabled) continue;
          
          switch (rule.type) {
            case 'dca':
              await this.executeDCA(rule);
              break;
            case 'stop-loss':
              await this.checkStopLoss(rule);
              break;
            case 'take-profit':
              await this.checkTakeProfit(rule);
              break;
          }
        }

        // Wait before next check
        await this.sleep(60000); // Check every minute
      } catch (error) {
        console.error('Monitor error:', error.message);
        await this.sleep(5000);
      }
    }
  }

  /**
   * Execute DCA buy
   */
  async executeDCA(rule) {
    console.log(`📊 DCA: Buying ${rule.amount} ${rule.token}`);
    // Implementation: Get quote, execute swap
    // Alert via Telegram
  }

  /**
   * Check stop-loss
   */
  async checkStopLoss(rule) {
    // Implementation: Check if price dropped below threshold
  }

  /**
   * Check take-profit
   */
  async checkTakeProfit(rule) {
    // Implementation: Check if price rose above threshold
  }

  /**
   * Get current price
   */
  async getPrice(tokenMint) {
    const quote = await this.jupiter.getQuote(
      tokenMint,
      Jupiter.TOKENS.USDC,
      Jupiter.solToLamports(1),
      50
    );
    return {
      inputAmount: quote.inputAmount,
      outputAmount: quote.outputAmount,
      price: quote.outputAmount / quote.inputAmount,
    };
  }

  /**
   * Sleep helper
   */
  sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
  }
}

module.exports = SolanaTrader;