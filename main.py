
from agent import run_agent
from planner import create_plan


def main():
    print("=" * 50)
    print("       AI RESEARCH ASSISTANT AGENT")
    print("=" * 50)

    goal = input("\nEnter your research goal: ").strip()

    if not goal:
        print("Please enter a research goal.")
        return

    try:
        # Step 1: Create and display the research plan
        print("\n🧠 Creating research plan...")

        plan = create_plan(goal)

        print("\n========== RESEARCH PLAN ==========")
        print(f"Goal: {plan['goal']}")

        for step in plan["steps"]:
            print(f"\nStep {step['step']}: {step['description']}")

        print("\n===================================")

        # Step 2: Start the autonomous research agent
        report = run_agent(goal)

        # Step 3: Save the report
        with open(
            "outputs/reports/research_report.md",
            "w",
            encoding="utf-8"
        ) as file:
            file.write(report)

        print("\n✅ Report saved successfully!")
        print("Location: outputs/reports/research_report.md")

    except Exception as error:
        print(f"\n❌ Agent failed: {error}")


if __name__ == "__main__":
    main()
