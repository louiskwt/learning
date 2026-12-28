from user_queue import Queue


def matchmake(queue: Queue, user: tuple[str, str]) -> str:
    name, action = user
    if action == "leave":
        queue.search_and_remove(name)

    if action == "join":
        queue.push(name)

    if queue.size() < 4:
        return "No match found"
    else:
        user1 = queue.pop()
        user2 = queue.pop()
        return f"{user1} matched {user2}!"