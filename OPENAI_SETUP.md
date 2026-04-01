# OpenAI Integration Setup Guide

## Quick Start

1. **Get an OpenAI API Key**
   - Visit https://platform.openai.com/api-keys
   - Create an account or sign in
   - Generate a new API key

2. **Configure the Application**
   - Copy `.env.example` to `.env`:
     ```bash
     copy .env.example .env
     ```
   
   - Edit `.env` and add your API key:
     ```
     OPENAI_API_KEY=sk-your-actual-api-key-here
     OPENAI_MODEL=gpt-3.5-turbo
     ```

3. **Restart the Server**
   ```bash
   python web_app.py
   ```

4. **Test the Research Feature**
   - Navigate to http://localhost:5000/research
   - Ask any question
   - You should see AI-powered responses!

## Features

- **AI-Powered Responses**: Get intelligent answers using GPT models
- **URL Learning**: Paste any URL to learn from that webpage
- **Fallback Support**: Works with local content if API key not configured
- **Cost Tracking**: Uses efficient gpt-3.5-turbo by default

## Model Options

You can change the model in `.env`:
- `gpt-3.5-turbo` - Fast and cost-effective (recommended)
- `gpt-4` - More capable but slower and more expensive
- `gpt-4-turbo-preview` - Latest GPT-4 with better performance

## Troubleshooting

**"No API key" error:**
- Make sure `.env` file exists in the project root
- Verify the API key is correct
- Restart the server after adding the key

**API errors:**
- Check your OpenAI account has credits
- Verify the API key is active
- Check internet connection
