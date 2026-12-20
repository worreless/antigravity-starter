# Connect Payment Processing

**When to use:** when you have a working site and are ready to accept money.
**Who to choose:** analyze the project's geography. Default: Stripe. Suggest alternatives and a comparison.
**What it does:** integrates a payment system — you choose which one, the agent writes the code.
**Result:** a working payment button on the site, money arrives to you.

## Methodology (same for any payment provider)

1. The agent finds the SDK and documentation
2. The agent studies the integration
3. The agent writes the code
4. The agent writes instructions for what to configure in the payment provider dashboard
5. The agent checks security (keys only in `.env`)

## Prompt

```prompt
I want to connect [Stripe] to my project.

1. Find the official SDK and API documentation.
2. Study the documentation and understand the integration.
3. Add a payment button to the site. Context: [describe what users pay for, e.g.: "Pay for report — $2" or "Buy subscription — $5/mo"].
4. Write me a STEP-BY-STEP guide for what to do in the payment provider's dashboard: sign up, create a project, get keys.
5. Save all secret keys in the .env file. Nothing secret in the code.
6. Set up a webhook for successful payment notifications.

Do not connect real keys yet — let's get the setup sorted out first.
```

## Result

You get ready-to-use payment code in your project + instructions on what to do next. Once you sign up with the payment provider and get your keys, drop them into `.env`, deploy, and everything works.

## Security

⚠️ Critical:
- **Never** commit payment keys to git. Only in `.env`.
- **Never** put keys in client-side JS (they end up in the browser). Server side only.
- **Before pushing to prod** — rotate test keys to production keys.
- **Verify the webhook** using the provider's signature (otherwise anyone can forge a "payment succeeded" event).
