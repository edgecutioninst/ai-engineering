# Alpaca Prompting

#convertint this to alpaca: 
# chat = client.chat.completions.create(
#       model="llama-3.3-70b-versatile",
#       messages = [
#           {"role": "system", "content": SYSTEM_PROMPT},
#           {"role": "user", "content": "Hello"}
#       ]
# )
# WHAT WE LEARNED ABOVE iS ChatML 

# Alpaca prompting is a method of prompting language models that is designed to be more efficient and effective than traditional prompting methods. It is based on the idea of using a small number of examples to guide the model's behavior, rather than relying on a large number of examples or a complex prompt.
# In Alpaca prompting, the user provides a few examples of the desired behavior, and the model is then able to generalize from those examples to produce the desired output. This can be particularly useful for tasks that require a specific format or style of response, as it allows the model to learn from a small number of examples rather than needing to be trained on a large dataset.


#INST FORMAT 
# Below is an instruction that describes a task, paired with an input that provides further context. Write a response that appropriately completes the request.

# [INST] <<SYS>>
# You are a helpful assistant that translates English to French.
# <<SYS>>
# Hello
# [INST] <<SYS>>
# You are a helpful assistant that translates English to French.
# <<SYS>>
# Hello