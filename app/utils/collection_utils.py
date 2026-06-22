def list_operations(items):

    return {
        "length": len(items),
        "sorted": sorted(items),
        "maximum": max(items),
        "minimum": min(items)
    }


def dictionary_operations(data):

    return {
        "keys": list(data.keys()),
        "values": list(data.values()),
        "size": len(data)
    }