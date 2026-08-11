from pipeline import run_pipeline, PipelineConfig

claims = [
    "The economy is improving faster than expected.",
    "Electric cars are more expensive to maintain than gasoline cars.",
    "Coffee consumption reduces the risk of heart disease.",
    "The new tax law benefits middle class families.",
    "The latest smartphone model has a longer battery life.",
    "The city is planning a new public transit line.",
    "Unemployment rates have reached a ten-year low.",
    "The vaccine rollout has slowed down due to distribution issues.",
    "Wildfire season is expected to be worse this year.",
    "The stock market hit a record high last week.",
    "Housing prices are cooling in major cities.",
    "The government is investing in renewable energy.",
    "Cyberattacks on hospitals are increasing globally.",
    "Tourism has rebounded after travel restrictions eased.",
    "A major tech company announced layoffs.",
    "Inflation is driving up grocery prices.",
    "The local university opened a new research facility.",
    "Scientists discovered a new planet outside the solar system.",
    "A famous athlete tested positive for doping.",
    "Air quality has improved due to pollution controls."
]

cfg = PipelineConfig(debug_print=False)

for idx, claim in enumerate(claims, start=1):
    print(f"CLAIM {idx}/{len(claims)}")
    print(f"CLAIM_TEXT: {claim}")
    result = run_pipeline(claim, cfg)
    print(f"articles_retrieved={result['articles_retrieved']}")
    print(f"articles_used={result['articles_used']}")
    print(f"verdict={result['verdict']['verdict']}")
    print(f"confidence={result['verdict']['confidence']}")
    for ev_idx, evidence in enumerate(result['evidences'], start=1):
        print(
            f"  EVIDENCE {ev_idx}: stance={evidence['stance']}, confidence={evidence.get('score', 0.0):.4f}, similarity={evidence['similarity']:.4f}, credibility={evidence['credibility']}, direct_match={evidence.get('direct_match', False)}"
        )
        print(f"    title={evidence['title']}")
        print(f"    source={evidence['source']}")
        print(f"    url={evidence['url']}")
        print(f"    sentence={evidence['best_sentence']}")
    print("-")
