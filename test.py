from app.core.config import get_settings

settings = get_settings()
print(f"Settings loaded: {settings.app_name}")
print(f"Settings loaded: {settings.openai_api_key}")
