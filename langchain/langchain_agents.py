# pip install -qU langchain langchain-openrouter
from dotenv import load_dotenv
from langchain.agents import create_agent


load_dotenv()


def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

def get_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Convert an amount between supported currencies using sample exchange rates."""
    rates = {
        ("USD", "INR"): 95.35,
        ("INR", "USD"): 1 / 95.35,
        ("USD", "EUR"): 0.87,
        ("EUR", "USD"): 1 / 0.87,
    }
    source = from_currency.upper()
    target = to_currency.upper()

    if source == target:
       converted_amount = amount
    else:
       rate = rates.get((source, target))
       if rate is None:
          return f"Conversion from {source} to {target} is not supported"
       converted_amount = amount * rate
    return f"{amount:.2f} {source} = {converted_amount:.2f} {target}"


agent = create_agent(
   model="openrouter:nvidia/nemotron-3.5-lightning:free",
   tools=[get_currency],
   system_prompt="You are a helpful currency conversion assistant."
)

result = agent.invoke(
   {
      "messages": [
         {
            "role": "user",
            "content": "Convert 100 USD to INR"
         }
      ]
   }
)
print(result["messages"][-1].content)