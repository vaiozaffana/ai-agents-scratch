


from app.modules.agents.search import ddgs_search
from app.modules.agents.decide import decide_next


def run_agent(prompt: str, max_steps: int = 5):
    search_history = []
    
    for step in range(1, max_steps + 1):
        decision = decide_next(prompt, search_history)
        print(f"[STEP {step}] action: {decision.action}")
        print(f"[REASON: {decision.reason}]")
        
        if decision.action == "answer":
            return decision.answer
        
        query = decision.query or prompt
        print(f"[QUERY: {query}]")
        results = ddgs_search(query)
        search_history.append({
            "query": query,
            "results": results
        })
    raise RuntimeError(f"Agent did not return an answer after {max_steps} steps.")

if __name__ == "__main__":
    user_input = input("Enter your prompt: ")
    result = run_agent(user_input)
    print("Agent's response:", result)