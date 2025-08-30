import asyncio
from agents import Agent, RunContextWrapper, Runner, function_tool
from pydantic import BaseModel
import rich
from connection import config

# Define the user context
class UserContext(BaseModel):
    user_id: int | str
    name: str
    last_order: str
    address: str
    favorite_food: str

# Create a user with context
user = UserContext(
    user_id=1312321,
    name="Ali Jawwad",
    last_order="Chicken Biryani",
    address="B-17, Karachi",
    favorite_food="Chicken Biryani"
)

# Define a tool to fetch user info
@function_tool
def get_order_suggestion(wrapper: RunContextWrapper[UserContext]) -> str:
    ctx = wrapper.context
    return (
        f"Shall I repeat your last order {ctx.last_order} "
        f"for dinner to {ctx.address}?"
    )

# Create the agent
personal_agent = Agent(
    name="SmartFoodAgent",
    instructions=(
        "You are a helpful food assistant. "
        "Always call the tool to suggest dinner based on the user's last order."
    ),
    tools=[get_order_suggestion]
)

# Main function
async def main():
    result = await Runner.run(
        personal_agent,
        input="Suggest me dinner for today",
        context=user,
        config=config
    )
    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
