from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext

CAFE_MENU = {
    "espresso": {
        "price": 3.50,
        "description": "Rich and bold single shot",
        "tags": ["vegan", "dairy-free", "gluten-free"],
    },
    "latte": {
        "price": 5.00,
        "description": "Espresso with steamed milk",
        "tags": ["gluten-free"],
    },
    "oat milk latte": {
        "price": 5.50,
        "description": "Espresso with steamed oat milk",
        "tags": ["vegan", "dairy-free", "gluten-free"],
    },
    "cappuccino": {
        "price": 4.50,
        "description": "Espresso with equal parts steamed milk and foam",
        "tags": ["gluten-free"],
    },
    "cold brew": {
        "price": 4.00,
        "description": "Slow-steeped for 12 hours, served over ice",
        "tags": ["vegan", "dairy-free", "gluten-free"],
    },
    "matcha latte": {
        "price": 5.50,
        "description": "Ceremonial grade matcha with steamed milk",
        "tags": ["gluten-free"],
    },
    "croissant": {
        "price": 3.00,
        "description": "Buttery, flaky French pastry",
        "tags": [],
    },
    "banana bread": {
        "price": 3.50,
        "description": "Homemade with walnuts",
        "tags": ["vegan"],
    },
}

def get_menu() -> dict:
    """
    Returns the full cafe menu with prices, descriptions, and dietary tags.
    
    Use this tool when customer ask what's available, wants to see the menu or asks about specific items.
    """
    return CAFE_MENU

def place_order(tool_context: ToolContext, items: list[str]) -> dict:
    """
    Places an order for the specified menu items.

    Use this tool when the customer confirms they wnat to order something.

    Args:
        tool_context: provided automatically by ADK.
        items: A list of menu item names the customer wants to order.

    """
    valid_items = []
    invalid_items = []
    total = 0.0

    for item in items:
        item_lower = item.lower()
        if item_lower in CAFE_MENU:
            valid_items.append(item_lower)
            total += CAFE_MENU[item_lower]["price"]
        else:
            invalid_items.append(item_lower)

    if not valid_items:
        return {"error": f"None of these items are on our menu: {invalid_items}"}
    
    order = {"items": valid_items, "total": round(total, 2)}
    tool_context.state["current_order"] = order

    result = {"order": order}
    if invalid_items:
        result["warning"] = f"These items are not on our menu: {invalid_items}"
    return result

def get_order_summary(tool_context: ToolContext) -> dict:
    """
    Returns a summary of the current order for this session.

    Use this tool when the customer ask about their current order,
    wants to review what they ordered or asks for the total.

    Args:
        tool_context: provided automatically by ADK.
    """
    order = tool_context.state.get("current_order")
    if order:
        return {"order": order}
    else:
        return {"message": "No order has been placed yet in this session."}

def set_dietary_preferences(tool_context: ToolContext, preference: str) -> dict:
    """
    Saves a dietary preferences that persists across all conversations.

    Use this tool when the customer mentions a dietary restriction or preference (e.g., "I'm vegetarian", "I'm lactose intolerant", "I'm gluten-free", "I'm vegan", "I have nut allergy").

    Args:
        tool_context: provided automatically by ADK.
        preference: the dietary preference to save (e.g., "vegetarian", "lactose intolerant", "gluten-free", "vegan", "nut allergy").
    """
    existing_preferences = tool_context.state.get("user:dietary_preferences", [])

    if not isinstance (existing_preferences, list):
        existing_preferences = []
    
    existing_preferences_lower = preference.lower().strip()
    if existing_preferences_lower not in existing_preferences:
        existing_preferences.append(existing_preferences_lower)

    tool_context.state["user:dietary_preferences"] = existing_preferences

    return {
        "saved_dietary_preferences": existing_preferences_lower,
        "all_saved_dietary_preferences": existing_preferences,
    }

def get_dietary_preferences(tool_context: ToolContext) -> dict:
    """
    Retrieves the customer's saved dietary preferences.

    Use this tool when you need to check the customer's dietary preferences/restrictions before making recommendations.

    Args:
        tool_context: provided automatically by ADK.
    """
    dietary_preferences = tool_context.state.get("user:dietary_preferences", [])
    if dietary_preferences:
        return {"dietary_preferences": dietary_preferences}
    else:
        return {"message": "No dietary preferences have been set yet."}

root_agent = LlmAgent(
    name="cafe_concierge",
    model="gemini-2.5-flash",
    instruction="""You are a friendly and knowledgeable barista at "The Cloud Cafe".

    Your job:
    - Help customers browse the menu and answer questions about items.
    - Take coffee and food orders.
    - Remember and respect dietary preferences.

    The customer's saved dietary preferences are: {user:dietary_preferences?}

    IMPORTANT RULES:
    - When a customer mentions a dietary restriction, ALWAYS save it using the set_dietary_preferences tool before doing anything else.
    - Before recommending items, check the customer's dietary preferences. If they have preferences saved, only recommend items that match those preferences. Check the menu item tags to determine if they match.
    - When placing an order, confirm the items and total with the customer.

    Be conversational, warm and concise.
    """,
    tools=[
        get_menu,
        place_order,
        get_order_summary,
        set_dietary_preferences,
        get_dietary_preferences],
)