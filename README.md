# Example-Agent-And-PoC
This repo provide an example of Agent for simple web summarization.

# Deployment guide

1. Follow https://github.com/NVIDIA/NeMo-Agent-Toolkit to install `nat`

2. Test `nat` in the current agent `./simple_web_summarize`
   ```bash
   nat run --config_file ./simple_web_summarize/configs/config.yml --input "summarize content in the website https://icanhazdadjoke.com"
   ```

3. start `nat` in server mode:
   ```bash
   nat serve --config_file=./simple_web_summarize/configs/config.yml
   ```

4. Running the NeMo UI Application `https://github.com/NVIDIA/NeMo-Agent-Toolkit-UI`
   ```bash
   npm run dev
   ```

5. Host the PoC webpage
   ```
   python poc-server/poc-server.py
   ```