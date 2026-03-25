from graph.workflow import build_workflow


def main():

    graph = build_workflow()

    query = input("Enter research topic: ")

    result = graph.invoke({
        "query": query,
        "research_notes": [],
        "draft_answer": "",
        "review_feedback": "",
        "final_answer": ""
    })

    print("\nFINAL ANSWER:\n")
    print(result["final_answer"])


if __name__ == "__main__":
    main()