from langchain_core.tools import tool, InjectedToolArg;
import requests
from typing import Annotated

@tool
def fetch_conversion_factor(base_currency: str, target_currency: str) -> float:
    """
    This function fetches the currency conversion factor between a given base currency and a target currency
    """;
    url = f'https://v6.exchangerate-api.com/v6/c754eab14ffab33112e380ca/pair/{base_currency}/{target_currency}';
    response = requests.get(url);

    return response.json();

@tool
def convert(base_currency_value: float, conversion_rate: Annotated[float, InjectedToolArg]) -> float:
    """REQUIRED: Use this tool to calculate the converted amount
    whenever a conversion factor has been retrieved.
    Do not calculate the converted amount mentally."""
    return base_currency_value * conversion_rate;

