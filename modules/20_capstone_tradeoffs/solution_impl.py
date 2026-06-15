"""Reference implementation for Capstone: Data Structure Tradeoffs."""

def recommend_structure(workload):
    needs_order = workload.get("ordered_iteration", False)
    many_prefix_queries = workload.get("prefix_queries", False)
    bounded_capacity = workload.get("bounded_capacity", False)
    approximate_membership = workload.get("approximate_membership", False)
    if approximate_membership:
        return "bloom_filter"
    if many_prefix_queries:
        return "trie"
    if bounded_capacity:
        return "lru_cache"
    if needs_order:
        return "binary_search_tree"
    return "hash_table"


def amortized_append_cost(appends, resize_costs):
    if appends <= 0:
        raise ValueError("appends must be positive")
    return (appends + sum(resize_costs)) / appends
