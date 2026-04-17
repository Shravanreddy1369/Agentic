print("Starting main.py")

from graph.workflow import build_graph
import os

print("Imports successful")

def save_output(state):
    print("Saving output...")
    os.makedirs("output", exist_ok=True)

    with open("output/tests.spec.ts", "w", encoding="utf-8") as f:
        for req_id, code in state.get("playwright_code", {}).items():
            f.write(f"// {req_id}\n")
            f.write(code + "\n\n")

def main():
    print("Inside main()")

    app = build_graph()
    print("Graph built")

    state = {
        "pdf_path": "sample/srs.pdf",
        "retry_count": 0
    }

    result = app.invoke(state)
    print("Graph executed")

    save_output(result)

    print("FINAL STATUS:", result["validation_report"]["status"])

if __name__ == "__main__":
    main()
