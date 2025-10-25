# Copyright 2025-present DatusAI, Inc.
# Licensed under the Apache License, Version 2.0.
# See http://www.apache.org/licenses/LICENSE-2.0 for details.

# flake8：noqa
from pydantic import BaseModel, Field
from typing import Optional

class ChatResponse(BaseModel):
    sql: Optional[str] = Field(None, description="final sql you generate. only include when generating SQL queries")
    output: str = Field(description="final response of this chat, should be in markdown format and contain your complete response")