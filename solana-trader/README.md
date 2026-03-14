# Solana Trading Bot - Gebruiksaanwijzing

## ⚠️ DISCLAIMER
**DIT IS GEEN FINANCIËEL ADVIES**
- Trading bots kunnen geld verliezen
- Test met kleine bedragen
- NOOIT meer riskeren dan je kunt missen

## 🚀 INSTALLATIE

```bash
# In workspace directory
cd ~/.openclaw/workspace/skills/solana-trader

# Installeer dependencies
npm install @solana/web3.js axios
```

## 📁 STRUCTUUR

```
solana-trader/
├── config/
│   └── rules.json      # Jouw trading regels
├── src/
│   ├── jupiter.js     # Jupiter API wrapper
│   └── trader.js      # Trading bot
└── SKILL.md           # Documentatie
```

## 🔐 VEILIGHEID

**NOOIT JE PRIVATE KEY OPSLAAN!**

De bot vraagt je private key ELKE KEER als je hem start:
- Private key wordt ALLEEN in RAM opgeslagen
- Wordt NIET naar schijf geschreven
- Wordt GEWIST als je de bot stopt

## ⚙️ CONFIGURATIE

Edit `config/rules.json`:

```json
{
  "rules": [
    {
      "name": "DCA SOL Daily",
      "type": "dca",
      "token": "SOL",
      "amount": 0.01,
      "interval": "24h",
      "enabled": true
    },
    {
      "name": "Stop-Loss 10%",
      "type": "stop-loss",
      "token": "SOL",
      "percentage": 10,
      "enabled": true
    }
  ]
}
```

## 🎮 GEBRUIK

### Start Bot
```
Jij: "Start trading bot"
Bot: "Voer je private key in (wordt niet opgeslagen):"
Jij: [voer key in]
Bot: "🚀 Bot gestart! Monitoring..."
```

### Status Check
```
Jij: "Trading status"
Bot: 
📊 Solana Trader Status
━━━━━━━━━━━━━━━━━━
Status: Running
Positions: 1 SOL
P&L: +5.2%
Pending: 0 orders
```

### Stop Bot
```
Jij: "Stop trading"
Bot: "🛑 Bot gestopt. Private key gewist."
```

## 📊 TRADING RULES

### DCA (Dollar Cost Averaging)
- Koopt regelmatig een vast bedrag
- Good for long-term accumulation
- Instelbaar: dagelijks, wekelijks

### Stop-Loss
- Verkoopt automatisch bij X% verlies
- Beschermt tegen grote dalingen
- Instelbaar: 5%, 10%, 20%

### Take-Profit
- Verkoopt automatisch bij X% winst
- Instelbaar percentage van positie
- Bijv: "Sell 50% bij 20% winst"

## 📱 ALERTS

De bot stuurt Telegram alerts voor:
- ✅ Trade uitgevoerd
- ⚠️ Stop-loss getriggerd
- 💰 Take-profit bereikt
- 🛑 Daily loss limit bereikt

## 🔧 ONTWIKKELING

De skill is een startpunt. Je kunt:
1. Extra trading rules toevoegen
2. Andere tokens supporten
3. Grid trading implementeren
4. Arbitrage strategieën toevoegen

## 🚧 STATUS

**HUIDIGE STATUS: BASIS SKELETON**

Volgende stappen:
1. ✅ Skill structuur
2. ✅ Jupiter API wrapper
3. ✅ Trading bot skeleton
4. ⏳ Solana wallet integratie
5. ⏳ Daadwerkelijke swap execution
6. ⏳ Telegram alerts integratie

## 📖 VOLGENDE STAP

Wil je dat ik:
1. De wallet integratie afmaak?
2. Telegram alerts toevoeg?
3. De swap execution implementeer?

Zeg maar wat je prio is!