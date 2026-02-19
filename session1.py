import random
import time

def reactive_bot(user_input):
    responses = {
        "hello": "Hi there! How can I help you?",
        "weather": "It's sunny outside.",
        "bye": "Goodbye!"
    }
    return responses.get(user_input.lower(), "I'm not sure how to respond.")

for msg in ["hello", "weather", "bye"]:
    print(f"You: {msg}")
    print(f"Bot: {reactive_bot(msg)}\n")

class AgenticAI:
    def __init__(self, goal="Assist user effectively"):
        self.goal = goal
        self.memory = []
 
    def perceive(self, user_input):
        self.memory.append(user_input)
        return f"Received input: {user_input}"
 
    def decide(self):
        if "weather" in self.memory[-1]:
            return "Would you like me to give a 3-day forecast?"
        elif "time" in self.memory[-1]:
            return "Let me check the system clock..."
        else:
            return "I'm aligning my next step with your goal."
 
    def act(self):
        decision = self.decide()
        print(f"🤖 Agent Action: {decision}")

agent = AgenticAI()
agent.perceive("Tell me the weather")
agent.act()
agent.perceive("What time is it?")
agent.act()