import random
import math


def optimize_schedule(
    power,
    duration,
    earliest,
    latest,
    tariffs,
    population_size=50,
    generations=100
):

    if not math.isfinite(power) or power <= 0:
        raise ValueError("Power must be positive.")

    if not isinstance(duration, int) or duration <= 0:
        raise ValueError("Duration must be a positive integer.")

    if not isinstance(earliest, int) or not isinstance(latest, int):
        raise ValueError("Time limits must be integers.")

    if not 0 <= earliest < latest <= 24:
        raise ValueError("Invalid operating time window.")

    if duration > latest - earliest:
        raise ValueError("Impossible appliance schedule.")

    if len(tariffs) != 24:
        raise ValueError("Exactly 24 hourly tariffs are required.")

    if any(not math.isfinite(t) or t < 0 for t in tariffs):
        raise ValueError("Invalid electricity tariff.")

    rng = random.Random(42)

    valid_starts = list(
        range(earliest, latest - duration + 1)
    )

    def cost(start):
        return power * sum(
            tariffs[start:start + duration]
        )

    population = [
        rng.choice(valid_starts)
        for _ in range(population_size)
    ]

    for generation in range(generations):

        population.sort(key=cost)

        new_population = population[:2]

        while len(new_population) < population_size:

            parent1 = min(
                rng.sample(population, 3),
                key=cost
            )

            parent2 = min(
                rng.sample(population, 3),
                key=cost
            )

            # Crossover
            child = round((parent1 + parent2) / 2)

            # Mutation
            if rng.random() < 0.20:
                child = rng.choice(valid_starts)

            child = max(
                earliest,
                min(child, latest - duration)
            )

            new_population.append(child)

        population = new_population

    best_start = min(population + [earliest], key=cost)

    baseline_cost = cost(earliest)
    optimized_cost = cost(best_start)

    savings = baseline_cost - optimized_cost

    return {
        "start_hour": best_start,
        "end_hour": best_start + duration,
        "energy_kwh": power * duration,
        "baseline_cost": round(baseline_cost, 2),
        "optimized_cost": round(optimized_cost, 2),
        "savings": round(savings, 2),
        "savings_percent": round(
            savings / baseline_cost * 100
            if baseline_cost > 0 else 0,
            2
        ),
        "constraints_satisfied": True
    }


if __name__ == "__main__":

    tariffs = [
        4 if h < 6 else
        10 if 18 <= h < 22 else
        6
        for h in range(24)
    ]

    result = optimize_schedule(
        power=2.0,
        duration=2,
        earliest=18,
        latest=24,
        tariffs=tariffs
    )

    print("GENOPT - GENETIC ALGORITHM")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("GA SCHEDULING COMPLETED")