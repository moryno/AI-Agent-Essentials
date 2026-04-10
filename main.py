from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

def get_temperature(city: str) -> float:
    """
    Get the current tempearture of a given city.
    """
    return 20.0


def main():
    user_input = input("Your question: ")
    prompt = f"""
    You are a helpful assistant. Answer the user's question in a friendly way.

    You can also use tools if you feel like they will help you provide a better answer.

    If you want to use one of these tools, you should output the tool name and its arguments in the following format:
        tool_name: arg1, arg2, ...
    For example:
        get_temperature: New York

    With that in mind, answer the user's question:
    <user-question>
     { user_input }
    </user-question>
    
    If you are request a tool, please output ONLY the tool call (as described above) and nothing else.
    """
    response = client.responses.create(
        model = "gpt-4o-mini",
        input=prompt
    )
    reply = response.output_text

    if reply.startswith("get_temperature"):
        arg = reply.split(":", 1)[1].strip()
        temperature = get_temperature(arg)
        prompt = f"""
            You are a helpful assistant. Answer the user's question in a friendly way.

            Here is the user's question:
            <user-question>
            { user_input }
            </user-question>

           You requested to use the get_temperature tool for the city "{arg}".
           Here is the result of using that tool:
           The current temperature in {arg} is {temperature}C. 
        """
        response = client.responses.create(
        model = "gpt-4o-mini",
        input=prompt
        )
        reply = response.output_text
        print(reply)
    else:
        print(reply)


if __name__ == "__main__":
    main()
