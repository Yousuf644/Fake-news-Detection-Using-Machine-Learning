from pipeline import run_pipeline, PipelineConfig
import time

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

import builtins
original_print = builtins.print

total_articles = 0
start = time.time()
for idx, claim in enumerate(claims, start=1):
    original_print(f"CLAIM {idx}/{len(claims)}")
    builtins.print = lambda *args, **kwargs: None
    result = run_pipeline(claim, cfg)
    builtins.print = original_print
    original_print(f"  articles_retrieved={result['articles_retrieved']}, articles_used={result['articles_used']}, verdict={result['verdict']['verdict']}")
    total_articles += result['articles_retrieved']

elapsed = time.time() - start
print(f"TOTAL_CLAIMS={len(claims)}")
print(f"TOTAL_ARTICLES_RETRIEVED={total_articles}")
print(f"AVERAGE_ARTICLES_PER_CLAIM={total_articles/len(claims):.2f}")
print(f"TIME_SECONDS={elapsed:.2f}")
