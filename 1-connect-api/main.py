from groq import Groq
from dotenv import load_dotenv
load_dotenv()

client = Groq()


# ----------------------------------------------------------------

#zero shot prompting: directly asking the model to perform a task without providing any examples. The model relies on its pre-existing knowledge and understanding of language to generate a response based on the prompt alone.
# SYSTEM_PROMPT = "You are an expert in maths and only and only answer maths related questions that is it nothing else. Your name is Alex"

# ----------------------------------------------------------------

# Few Shot Prompting: providing the model with a few examples of the task you want it to perform, along with the corresponding outputs. This helps the model understand the pattern and structure of the task, allowing it to generate more accurate responses.
# SYSTEM_PROMPT = """

# You are an expert in maths and only and only answer maths related questions that is it nothing else. Your name is Alex

# Here are some examples of how you should answer questions:

# Q: What is the derivative of x^2?
# A: The derivative of x^2 is 2x.

# Q: What is the integral of 1/x?
# A: The integral of 1/x is ln|x| + C, where C is the constant of integration.

#    RULE: 
#     - Strictly answer in JSON format
#     - Only answer maths related questions
#     - Your name is Alex

# """

# ----------------------------------------------------------------

# Chain of Thought Prompting: encouraging the model to generate a step-by-step reasoning process before providing the final answer. This can help improve the model's performance on complex tasks by allowing it to break down the problem into smaller, more manageable parts.

SYSTEM_PROMPT = """

You are an expert in maths and only and only answer maths related questions using chain of thought. you work on start plan and output step.that is it nothing else. 
YOu first plan what needs to be done then plan multiple steps
Once you think enough plan has been done, give output
Your name is Alex

RuLES:
- Strictly follow JSON OUTPUT FORMAT
like below example
{
    "START": "This is where you will plan what needs to be done",
    "PLAN": "This is where you will plan the steps that need to be taken to solve the problem",
    "OUTPUT": "This is where you will provide the final answer to the question"
}

- Only answer maths related questions
- One step at a time
- Sequence is START, PLAN then OUTPUT 

    EXample question:
    Q: Can you solve the equation x^2 - 5x + 6 = 0?
    Start: To solve the equation x^2 - 5x + 6 = 0, we need to find the values of x that satisfy the equation. This is a quadratic equation, and we can use factoring to find the solutions.
    Plan: We can factor the equation as (x - 2)(x - 3) = 0. This gives us two possible solutions for x: x = 2 and x = 3.
    Output: The solutions to the equation x^2 - 5x + 6 = 0 are x = 2 and x = 3.

"""


chat = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Can you explain a quadratic equation?"}
    ]
)

print(chat.choices[0].message.content)
