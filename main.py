import json
from PromptClaude import prompt_claude

def main():
    
    # initialize chat history array
    history = []
    # initialize tool array to keep track of last called tool
    last_tool_used = [""]
    # create prompt that mentions tool use and add it to chat history array
    prompt = """
    You are a helpful assistant that can make use of tools.
    Given a set of tools provided to you, I want you to take the given user input below and respond with me only with the tool you need to use.
    You must also respond with the arguments for the tool if necessary.

    <user_inquiry>
        {user_inquiry}
    </user_inquiry>
    """

    # while loop
    while True:
        # prompt user for info or explain how to exit
        user_input = input("What can I help you with? (type 'exit' to exit): ")
        
        # if user wants to exit
        if user_input.lower() == "exit":
            # break out of the program
            break
        
        # initialize loop variable
        loop_amnt = 3
        
        # format and append user prompt into history array
        history.append({"role": "user", "content": prompt.format(user_inquiry=user_input)})
        
        # run research tools for loop_amnt iterations
        while loop_amnt > 0:
            prompt_claude(history, last_tool_used)
            loop_amnt -= 1
            
        # if the last called tool isn't the summarize tool
        if last_tool_used[0] != "summarize_tool_calls":
            
            print("Tool threshold hit, summarizing all tool results...")
            
            # ask claude to summarize everything gathered
            history.append({"role": "user", "content": "You have gathered enough information. Now call summarize_tool_calls to summarize all the research results for the user."})
            prompt_claude(history, last_tool_used)
            
        # reset the chat history array
        history = []
        
        # reset last tool used array
        last_tool_used = [""]

main()