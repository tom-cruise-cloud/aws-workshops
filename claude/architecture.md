# Architecture

This is a Python workshop project using Streamlit for the frontend and Amazon Bedrock for LLM integration.

## Key decisions
- Use `boto3` for all AWS service interactions
- Use `streamlit` for UI components — do not introduce other web frameworks
- Keep LLM prompt templates in separate files under `prompts/`
- All environment-specific config should come from environment variables, not hardcoded values
