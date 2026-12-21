import chromadb


col = chromadb.PersistentClient(path="./chroma").get_or_create_collection("plantas")

EVAL = [
    ("what plants are good for shade?", ["HouseplantsCareSheet-3", "HouseplantsCareSheet-7"]),
    ("how much light does a plant in low light need?", ["HouseplantsCareSheet-0", "HouseplantsCareSheet-7"]),
    ("what is the common name of Sansevieria?", ["HouseplantsCareSheet-3", "HouseplantsCareSheet-6", "HouseplantsCareSheet-7", "HouseplantsCareSheet-8"]),
    ("which plants like bright light?", ["HouseplantsCareSheet-3", "HouseplantsCareSheet-4", "HouseplantsCareSheet-5", "HouseplantsCareSheet-7"]),
    ("what is the leading cause of death in houseplants?", ["CaringforPlants_v2-4"]),
    ("how do I know when my plant needs water again?", ["CaringforPlants_v2-4", "CaringforPlants_v2-5"]),
    ("my plant is wilting even though I water it twice a day, why?", ["CaringforPlants_v2-4", "CaringforPlants_v2-5", "CaringforPlants_v2-6"]),
    ("what does N-P-K mean on a fertilizer bag?", ["CaringforPlants_v2-15"]),
    ("how do I prevent transplant shock?", ["CaringforPlants_v2-11", "CaringforPlants_v2-13"]),
    ("the roots are coming out of the bottom of the pot, what should I do?", ["CaringforPlants_v2-13"]),
    ("what soil pH do blueberries prefer?", ["CaringforPlants_v2-32", "CaringforPlants_v2-33"]),
    ("what is photoperiod?", ["CaringforPlants_v2-8", "CaringforPlants_v2-9"]),
    ("how many hours of light does a plant need to flower?", ["CaringforPlants_v2-8", "CaringforPlants_v2-9"]),
    ("how can I keep a plant in total darkness for an experiment?", ["CaringforPlants_v2-22", "CaringforPlants_v2-23"]),
    ("is tap water ok for my plants?", ["CaringforPlants_v2-4", "CaringforPlants_v2-32"]),
    ("when is the best time to repot a plant?", ["HouseplantsCareSheet-2"]),
    ("qual a principal causa de morte de plantas de casa?", ["CaringforPlants_v2-4"]),
    ("qual pH do solo os mirtilos preferem?", ["CaringforPlants_v2-32", "CaringforPlants_v2-33"]),
    ("o que é fotoperíodo?", ["CaringforPlants_v2-8", "CaringforPlants_v2-9"]),
    ("quando é a melhor época pra trocar a planta de vaso?", ["HouseplantsCareSheet-2"])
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
