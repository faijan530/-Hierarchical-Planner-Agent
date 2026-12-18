from agents.planner_agent import create_planner_agent


def main():

    print("\n===================================")
    print("     HIERARCHICAL PLANNER AGENT")
    print("===================================")

    goal = input("\nEnter your project goal: ").strip()

    if not goal:
        print("Please enter a valid goal.")
        return

    planner = create_planner_agent()

    print("\nGenerating your project plan...\n")

    result = planner.invoke({
        "goal": goal
    })

    print("\n===================================")
    print("          GENERATED PLAN")
    print("===================================\n")

    if isinstance(result.content, str):
        print(result.content)
    else:
        for block in result.content:
            if block.get("type") == "text":
                print(block.get("text", ""), end="")
if __name__ == "__main__":
    main()