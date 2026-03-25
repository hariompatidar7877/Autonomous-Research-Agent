def resume_from_checkpoint(graph, config):

    print("\nResuming previous session...\n")

    state = graph.get_state(config)

    return state