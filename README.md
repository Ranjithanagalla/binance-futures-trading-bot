\# Binance Futures Trading Bot (Testnet)



A structured Python CLI application to interact with the Binance Futures Testnet (USDT-M). This project was built as a technical assessment for Primetrade.ai.



\## Features

\- \*\*Market Orders:\*\* Instant execution at current market price.

\- \*\*Limit Orders:\*\* Execution at a specified price.

\- \*\*Logging:\*\* All API interactions and errors are recorded in `trading\_bot.log`.

\- \*\*Security:\*\* Uses environment variables for API key management.



\## Setup \& Installation



1\. \*\*Clone/Extract\*\* the project folder.

2\. \*\*Install Dependencies:\*\*

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```

3\. \*\*Configure Environment:\*\*

&#x20;  Create a `.env` file in the root directory and add your Binance Testnet keys:

&#x20;  ```env

&#x20;  BINANCE\_API\_KEY=your\_api\_key\_here

&#x20;  BINANCE\_API\_SECRET=your\_api\_secret\_here

&#x20;  ```



\## Usage Examples



\### Place a Market Buy Order:

```bash

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

```



\### Place a Limit Sell Order:

```bash

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000

```



\## Project Structure

\- `cli.py`: Entry point for user commands.

\- `bot/client.py`: Wrapper for Binance API interactions.

\- `bot/logging\_config.py`: Centralized logging setup.

\- `trading\_bot.log`: Log file capturing execution details.



