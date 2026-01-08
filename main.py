from mcp.server.fastmcp import FastMCP

# Create an MCP server for managing a simple in memory to-do list
mcp = FastMCP("AI To-Do List")

# In-memory storage for to-do items
todo_list = []

@mcp.tool()
def add_todo(item: str) -> str:
    """
    Add a new to-do item to the list.
    
    Args:
        item (str): The task to be added to the list.

    Returns:
        str: Confirmation message indicating the item was added.
    """
    todo_list.append(item)
    return f'Task "{item}" added to the to-do list.'

@mcp.tool()
def get_todos() -> list:
    """
    Retrieve the current list of to-do items.
    
    Returns:
        list: The list of to-do items.
    """
    if not todo_list:
        return ["The to-do list is currently empty."]
    return "\n".join(f"{idx + 1}. {task}" for idx, task in enumerate(todo_list))

@mcp.tool()
def remove_todo(index: int) -> str:
    """
    Remove a to-do item by its index.
    
    Args:
        index (int): The index of the task to be removed (1-based).
    Returns:
        str: Confirmation message indicating the item was removed or an error message.
    """
    if 1 <= index <= len(todo_list):
        removed_item = todo_list.pop(index - 1)
        return f'Task "{removed_item}" removed from the to-do list.'
    else:
        return "Error: Invalid index. Please provide a valid task number."
    
    
@mcp.tool()
def update_todo(index: int, new_item: str) -> str:
    """
    Update an existing to-do item by its index.
    
    Args:
        index (int): The index of the task to be updated (1-based).
        new_item (str): The new task description.

    Returns:
        str: Confirmation message indicating the item was updated or an error message.
    """
    if 1 <= index <= len(todo_list):
        old_item = todo_list[index - 1]
        todo_list[index - 1] = new_item
        return f'Task "{old_item}" updated to "{new_item}".'
    else:
        return "Error: Invalid index. Please provide a valid task number."
    
@mcp.resource("todos://latest")
def latest_todos() -> list:
    """
    Resource to get the latest to-do item.
    
    Returns:
        list: The latest task or default message if the list is empty
    """
    return todo_list[-1] if todo_list else "The to-do list is currently empty."

@mcp.prompt()
def todo_summary_prompt() -> str:
    """
    Generate a prompt asking the AI to summarize the current to-do list.
    
    Returns:
        str: AI-ready prompt or a default message if list is empty.
    """
    if not todo_list:
        return "Your to-do list is empty."
    summary = "Here are your current to-do items:\n"
    summary += "\n".join(f"{idx + 1}. {task}" for idx, task in enumerate(todo_list))
    summary += "\nPlease provide a summary of these tasks."
    return summary

if __name__ == "__main__":
    mcp.run(transport="stdio")
    