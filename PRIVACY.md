# Privacy Policy

This privacy policy describes how the **Vaneform** plugin for Dify handles data.

## What the plugin sends

When a Dify Workflow, Chatflow, or Agent invokes a Vaneform tool (or validates credentials), the plugin sends HTTPS requests to the Vaneform API (`https://vaneform.com/api/v1/*`) containing:
- The public domain names or hostnames provided as tool inputs (plus optional `include` or `idempotency_key` parameters)
- Your Vaneform Bearer API key in the `Authorization` HTTP header

No other third party receives data from this plugin.

## What the plugin collects, stores, or logs

The plugin itself does not collect, store, persist, or log any user queries or personal data. It holds no local database and writes no files between invocations. Your API key is stored by Dify as an encrypted provider credential.

## How Vaneform processes requests

Vaneform processes API requests to return domain traffic and registry responses and records operational account/usage metadata (endpoint, timestamp, credit balance, and rate-limit counters) for billing and abuse prevention. See Vaneform's privacy terms at https://vaneform.com/privacy.

## Contact

Questions about this privacy policy: support@vaneform.com
