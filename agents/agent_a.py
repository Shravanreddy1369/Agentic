def agent_a(state):
    print("Agent A running")

    state["requirements"] = [
        {
            "id": "FR-FA-01",
            "url": "/login",
            "scenario": "Valid login",
            "steps": [
                "Enter username",
                "Enter password",
                "Click Login"
            ],
            "expected": "Navigate to secure area"
        }
    ]

    state["base_url"] = "https://the-internet.herokuapp.com"

    return state
