import chromadb


col = chromadb.PersistentClient(path="./chroma").get_or_create_collection("plantas")

EVAL = [
    ("what plants are good for shade?", ["HouseplantsCareSheet-3", "HouseplantsCareSheet-7"]),
    ("how much light does a plant in low light need?", ["HouseplantsCareSheet-0", "HouseplantsCareSheet-7"]),
    ("what is the common name of Sansevieria?", ["HouseplantsCareSheet-3", "HouseplantsCareSheet-6", "HouseplantsCareSheet-7", "HouseplantsCareSheet-8"]),
    ("which plants like bright light?", ["HouseplantsCareSheet-3", "HouseplantsCareSheet-4", "HouseplantsCareSheet-5", "HouseplantsCareSheet-7"]),
    ]


def first_hit_rank(retrieved_ids: list[str], expected_ids: list[str]) -> int | None:
    """1-based position of the first retrieved id that is in expected_ids, or None."""
  
    for i, chunk_id in enumerate(retrieved_ids, start=1):
        if chunk_id in expected_ids:
            return i
    return None


def eval_calculator():
    total = len(EVAL)
    hit3 = hit8 = 0
    reciprocal_sum = 0.0
    for question, expected_ids in EVAL:
        retrieved_ids = col.query(query_texts=[question], n_results=8)["ids"][0]
        rank = first_hit_rank(retrieved_ids, expected_ids)

        if rank is not None:
            hit8 += 1
            if rank <= 3:
                hit3 += 1
            reciprocal_sum += 1 / rank
        print(f"{'HIT' if rank else 'MISS':4} rank={rank}  {question}")

    print(f"\nHit@3: {hit3}/{total}   Hit@8: {hit8}/{total}   "
          f"MRR: {reciprocal_sum / total:.2f}")


def _selfcheck():
    retrieved = ["a", "b", "c"]
    assert first_hit_rank(retrieved, ["b"]) == 2, "first expected id is at rank 2"
    assert first_hit_rank(retrieved, ["c", "b"]) == 2, "earliest match wins, not list order"
    assert first_hit_rank(retrieved, ["z"]) is None, "no expected id retrieved -> None"
    print("selfcheck ok")


if __name__ == "__main__":
    _selfcheck()
    eval_calculator()
