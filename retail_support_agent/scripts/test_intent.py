from app.graph.nodes import classify_intent_node

result = classify_intent_node({
    "question": "Where is my latest order?",
})

print("Detected intent:", result["intent"])