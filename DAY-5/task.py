
import os
import chromadb

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver

# Set GROQ_API_KEY in your environment before running.
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# 1. FAQ knowledge base
FAQS = {
    "delivery": "We deliver within 5 km of the bakery. Delivery is Rs 50, free for orders above Rs 1,000.",
    "payment": "We accept UPI and cash. Orders above Rs 1,000 need a 50% advance by UPI.",
    "cancellation": "Cancellation is free up to 12 hours before pickup. After that, the advance is not refunded.",
    "photo_cake": "Photo cakes and custom designs need 48 hours' notice.",
    "notice": "Regular orders need 24 hours' notice.",
    "eggless": "All our cakes have eggless versions at the same price.",
    "allergens": "Plum cake contains nuts and dried fruit. Cupcakes and chocolate cake are nut-free.",
    "storage": "Keep cakes in the fridge and eat them within 3 days.",
    "message": "A message on the cake is free, up to 20 letters.",
    "candles": "Candles are free with every cake.",
    "discounts": "Bulk-order discounts need the owner's approval.",
    "pickup": "Pickup is during opening hours: Monday to Saturday 9 am to 8 pm, Sunday 10 am to 6 pm."
}

# 2. Store FAQs in ChromaDB
client = chromadb.Client()

faq = client.get_or_create_collection(
    name="sweet_crumbs_faq"
)

faq.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)

print(faq.count(), "facts stored")


# 3. Search tool
@tool
def search_faq(question: str) -> str:
    """Search Sweet Crumbs' policies and FAQs.
    Use for questions about delivery, payment, cancellation,
    photo cakes, allergens, storage, candles and cake messages.
    """
    results = faq.query(
        query_texts=[question],
        n_results=3
    )

    return "\n".join(results["documents"][0])


# 4. Agent instructions
SYSTEM = """
ROLE: You are the friendly assistant for Sweet Crumbs Home Bakery.

RULES:
Use get_price for prices and is_open for timings.
Never guess them.

For any policy question, use search_faq and answer
ONLY from what it returns.

If the answer isn't there, say:
"I'll check with the owner."

Before log_order, make sure you have name, item,
quantity and pickup date. Ask if anything is missing.

FORMAT:
Under 60 words, friendly, English or Telugu
matching the customer.
"""

# 5. Create agent with conversation memory
# get_price, is_open and log_order are your Day 4 tools.
agent = create_agent(
    model=llm,
    tools=[get_price, is_open, log_order, search_faq],
    system_prompt=SYSTEM,
    checkpointer=InMemorySaver()
)


# 6. Chat function with thread memory
def chat(thread_id: str, text: str) -> str:
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:
        result = agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": text}
                ]
            },
            config
        )

        return result["messages"][-1].content

    except Exception as e:
        print("Agent error:", e)
        return "Sorry, I'm a little busy. Please try again."


# 7. Test conversation memory
print(chat("ravi", "Hi, I'm Ravi. Do you deliver? My order is about Rs 1,300."))
print(chat("ravi", "Does the plum cake have nuts?"))

print(chat("sravani", "Can I cancel tomorrow morning if I pick up tomorrow evening?"))

print(chat("ravi", "What's my name, and will I pay for delivery?"))
