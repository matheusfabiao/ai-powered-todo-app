from todo.models import AITodoItemSteps



def __get_steps_example_prompt():
    example_todo_item_steps = AITodoItemSteps(steps=[
        "Example Item 1",
        "Example Item 2",
        "Example Item 3",
        "Example Item 4",
        "Example Item 5",
        "Example Item 6",
    ])
    return example_todo_item_steps


def get_steps_ai_prompt(title: str, description: str):
    
    example_todo_item_steps = __get_steps_example_prompt()
    
    return f"""
        Generate the steps required to complete the following task and return them as a JSON object:
        
        The following is the title of the task:
        <task_title>
        {title}
        </task_title>
        
        The following is the description of the task:
        <task_description>
        {description}
        </task_description>
        
        The following is an exemple of the exact format your JSON response must be in:
        <example>
        {example_todo_item_steps.model_dump_json(indent=4)}
        </example>
        
        Instructions:
        - Create a list of steps to complete the task.
        - Generate a valid JSON object that matches the above schema.
        - Return only valid JSON with no additional text, markdown or explanations.
        - Your output should be structured exactly like the example above, but with different and real values.
        - Do not include ``` or ```JSON in your response.
        - Do not wrap anything around the JSON object.
        """
