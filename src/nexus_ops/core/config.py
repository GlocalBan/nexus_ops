from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(hide_input_in_errors=True)

    database_url: str
    llm_api_key: SecretStr
    max_retries: int

    @model_validator(mode="before")
    @classmethod
    def validate_environment(cls, data: object) -> object:
        # Gợi ý: kiểm tra giá trị thô trước khi Pydantic ép kiểu.
        raise NotImplementedError("TODO: Kiểm tra kiểu dữ liệu môi trường và giới hạn thử lại.")
