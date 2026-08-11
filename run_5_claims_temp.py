from pipeline import run_pipeline, PipelineConfig

claims = [
    "The economy is improving faster than expected.",
    "Electric cars are more expensive to maintain than gasoline cars.",
    "Coffee consumption reduces the risk of heart disease.",
    "The new tax law benefits middle class families.",
    "The latest smartphone model has a longer battery life.",
]

cfg = PipelineConfig(debug_print=False)

for idx, claim in enumerate(claims, start=1):
    print(f"=== CLAIM {idx}/{len(claims)} ===")
    print(f"CLAIM: {claim}")
    result = run_pipeline(claim, cfg)
    print(f"articles_retrieved= {result['articles_retrieved']}")
    print(f"articles_used= {result['articles_used']}")
    print(f"verdict= {result['verdict']['verdict']}")
    print(f"confidence= {result['verdict']['confidence']}")
    print(f"reason= {result['verdict']['reason']}")
    for ev_idx, evidence in enumerate(result['evidences'], start=1):
        print(
            f"  EVIDENCE {ev_idx}: stance={evidence.get('stance')}, "
            f"direct_match={evidence.get('direct_match', False)}, "
            f"similarity={evidence.get('similarity', 0.0):.4f}, "
            f"overlap_ratio={evidence.get('overlap_ratio', 0.0):.4f}"
        )
        print(f"    source={evidence.get('source')}, title={evidence.get('title')}")
        print(f"    sentence={evidence.get('best_sentence')[:180]}")
    print()
