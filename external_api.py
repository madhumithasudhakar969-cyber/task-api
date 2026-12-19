
import httpx

from task_manager import add_task

URL = "https://jsonplaceholder.typicode.com/todos?_limit=3"


def import_tasks():
    response = httpx.get(URL, timeout=10)
    response.raise_for_status()
    return [add_task(item["title"]) for item in response.json()]


if __name__ == "__main__":
    try:
        for task in import_tasks():
            print("Added:", task["id"], task["title"])
    except httpx.HTTPError as e:
        print("API error:", e)