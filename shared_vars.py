## Dynamic variables, shared accross the project
has_done_something = False
threads = []


def reset_shared_vars():
    global has_done_something
    global creation_threads

    has_done_something = False
    creation_threads = []
