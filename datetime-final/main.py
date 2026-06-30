from langchain_core.messages import HumanMessage
from graph import agent

if __name__ == "__main__":
    print(" type 'q' to exit\n")
    while True:
        user_input = input("userinput: ")
        if user_input.lower() == "q":
            break
        messages = [HumanMessage(content=user_input)]
        messages = agent.invoke({"messages": messages})
        for m in messages["messages"]:
            m.pretty_print()
        print()
