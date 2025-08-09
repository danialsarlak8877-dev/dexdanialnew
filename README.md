[README.md](https://github.com/user-attachments/files/21693783/README.md)
# Dex Danial - Render Ready

This repository is prepared to deploy the Dex Danial Telegram bot on Render.com.

## How to use

1. Create a new GitHub repository and push these files.
2. Sign in to https://render.com using GitHub.
3. Create a new **Web Service** and connect your GitHub repo `dex-danial`.
4. Use the following build/start commands:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python main.py`
5. Set environment variables in Render dashboard:
   - `TOKEN` = your Telegram bot token
   - `ETHERSCAN_API_KEY` (optional)
   - `BSCSCAN_API_KEY` (optional)
   - `SOLANA_RPC` (optional, e.g., https://api.mainnet-beta.solana.com)
6. Deploy and test the bot in Telegram with `/start`.
