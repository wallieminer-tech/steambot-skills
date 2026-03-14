/**
 * Jupiter API Wrapper
 * Free API for Solana swaps - no API key needed
 */

const axios = require('axios');

const JUPITER_QUOTE_API = 'https://quote-api.jup.ag/v6';

class Jupiter {
  constructor() {
    this.client = axios.create({
      baseURL: JUPITER_QUOTE_API,
      timeout: 30000,
    });
  }

  /**
   * Get quote for a swap
   * @param {string} inputMint - Input token mint address
   * @param {string} outputMint - Output token mint address
   * @param {number} amount - Amount in lamports (1 SOL = 1e9 lamports)
   * @param {number} slippageBps - Slippage in basis points (50 = 0.5%)
   */
  async getQuote(inputMint, outputMint, amount, slippageBps = 50) {
    try {
      const response = await this.client.get('/quote', {
        params: {
          inputMint,
          outputMint,
          amount,
          slippageBps,
        },
      });
      return response.data;
    } catch (error) {
      throw new Error(`Jupiter quote failed: ${error.message}`);
    }
  }

  /**
   * Get swap transaction
   * @param {object} quoteResponse - Quote from getQuote
   * @param {string} userPublicKey - User's wallet public key
   */
  async getSwap(quoteResponse, userPublicKey) {
    try {
      const response = await this.client.post('/swap', {
        quoteResponse,
        userPublicKey,
        wrapAndUnwrapSol: true,
      });
      return response.data;
    } catch (error) {
      throw new Error(`Jupiter swap failed: ${error.message}`);
    }
  }

  /**
   * Get token list
   */
  async getTokenList() {
    try {
      const response = await axios.get('https://token.jup.ag/strict');
      return response.data;
    } catch (error) {
      throw new Error(`Failed to get token list: ${error.message}`);
    }
  }

  /**
   * Common token mints
   */
  static TOKENS = {
    SOL: 'So11111111111111111111111111111111111111112',
    USDC: 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v',
    USDT: 'Es9vMFrzaCERmJfrF4H2FYD4K2NzSwMcNvZqkX6vCJvD',
    RAY: '4k3Dyjzvzw8eV5p7Y5z5v5z3R5Y5z5v5z5v5z5v5z5v5z',
    BONK: 'DezXAZ8z7Pnrn9J9z5Y5v5z5v5z5v5z5v5z5v5z5v5z5v',
  };

  /**
   * Convert SOL to lamports
   */
  static solToLamports(sol) {
    return Math.floor(sol * 1e9);
  }

  /**
   * Convert lamports to SOL
   */
  static lamportsToSol(lamports) {
    return lamports / 1e9;
  }
}

module.exports = Jupiter;