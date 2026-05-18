def get_recommendation(tasks):

    urgent_tasks = []

    for task in tasks:

        if task["status"] != "Selesai":

            urgent_tasks.append(task)

    return {
        "message":
        "Kerjakan task yang deadline paling dekat terlebih dahulu.",
        "tasks": urgent_tasks
    }