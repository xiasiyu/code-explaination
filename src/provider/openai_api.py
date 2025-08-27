import logging
from typing import NamedTuple

import openai
from retrying import retry

from src.config import Config, CONFIG, Singleton
from src.provider.gpt_api import BaseLLM
from src.schema import Message
from src.utils.token_counter import (
    get_max_completion_tokens,
    messages_to_list_dict,
    TOKEN_COSTS,
)


class Costs(NamedTuple):
    total_prompt_tokens: int
    total_completion_tokens: int
    total_cost: float
    total_budget: float


class CostManager(metaclass=Singleton):
    """计算使用接口的开销"""

    def __init__(self):
        self.total_prompt_tokens = 0
        self.total_completion_tokens = 0
        self.total_cost = 0
        self.total_budget = 0

    def update_cost(self, prompt_tokens, completion_tokens, model):
        """
        Update the total cost, prompt tokens, and completion tokens.

        Args:
        prompt_tokens (int): The number of tokens used in the prompt.
        completion_tokens (int): The number of tokens used in the completion.
        model (str): The model used for the API call.
        """
        self.total_prompt_tokens += prompt_tokens
        self.total_completion_tokens += completion_tokens
        cost = (
            prompt_tokens * TOKEN_COSTS[model]["prompt"]
            + completion_tokens * TOKEN_COSTS[model]["completion"]
        ) / 1000
        self.total_cost += cost
        logging.info(
            f"Total running cost: ${self.total_cost:.3f} | Max budget: ${CONFIG.max_budget:.3f} | "
            f"Current cost: ${cost:.3f}, prompt_tokens: {prompt_tokens}, completion_tokens: {completion_tokens}"
        )
        CONFIG.total_cost = self.total_cost

    def get_total_prompt_tokens(self):
        """
        Get the total number of prompt tokens.

        Returns:
        int: The total number of prompt tokens.
        """
        return self.total_prompt_tokens

    def get_total_completion_tokens(self):
        """
        Get the total number of completion tokens.

        Returns:
        int: The total number of completion tokens.
        """
        return self.total_completion_tokens

    def get_total_cost(self):
        """
        Get the total cost of API calls.

        Returns:
        float: The total cost of API calls.
        """
        return self.total_cost

    def get_costs(self) -> Costs:
        """获得所有开销"""
        return Costs(
            self.total_prompt_tokens,
            self.total_completion_tokens,
            self.total_cost,
            self.total_budget,
        )


class OpenAIAPI(BaseLLM):
    def __init__(self, config: Config = CONFIG):
        self._cost_manager = CostManager()
        self.auto_max_tokens = True
        self.model = config.model_name
        self.llm = openai
        self.llm.api_key = config.openai_api_key

    def _cons_kwargs(self, messages: list[dict]) -> dict:
        if CONFIG.openai_api_type == "azure":
            kwargs = {
                "deployment_id": CONFIG.deployment_id,
                "messages": messages,
                "max_tokens": self.get_max_tokens(messages),
                "n": 1,
                "stop": None,
                "temperature": 0,
            }
        else:
            kwargs = {
                "model": self.model,
                "messages": messages,
                "max_tokens": self.get_max_tokens(messages),
                "n": 1,
                "stop": None,
                "temperature": 0,
            }
        kwargs["timeout"] = 3
        return kwargs

    @retry(
        stop_max_attempt_number=3,
        wait_fixed=1000,
        retry_on_exception=lambda e: isinstance(e, openai.error.APIError),
    )
    def completion(self, messages: list[Message]) -> dict:
        prompt = self._cons_kwargs(messages_to_list_dict(messages))
        rsp = self.llm.ChatCompletion.create(**prompt)
        self._update_costs(rsp.get("usage"))
        return rsp

    async def acompletion(self, messages: list[Message]):
        pass

    async def acompletion_text(self, messages: list[Message], stream=False) -> str:
        pass

    def get_max_tokens(self, messages: list[dict]):
        if not self.auto_max_tokens:
            return CONFIG.max_tokens_rsp
        return get_max_completion_tokens(messages, self.model, CONFIG.max_tokens_rsp)

    def _update_costs(self, usage: dict):
        if CONFIG.calc_usage:
            try:
                prompt_tokens = int(usage["prompt_tokens"])
                completion_tokens = int(usage["completion_tokens"])
                self._cost_manager.update_cost(
                    prompt_tokens, completion_tokens, self.model
                )
            except Exception as e:
                logging.error("updating costs failed!", str(e))

    def get_costs(self) -> Costs:
        return self._cost_manager.get_costs()
