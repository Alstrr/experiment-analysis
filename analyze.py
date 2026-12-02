from random import Random

from scipy.stats import ttest_ind


def main():
    rng = Random(42)
    control = [rng.gauss(120, 45) for _ in range(1500)]
    treatment = [rng.gauss(125, 55) for _ in range(1500)]

    effect = sum(treatment) / len(treatment) - sum(control) / len(control)
    result = ttest_ind(treatment, control, equal_var=False)
    interval = result.confidence_interval(confidence_level=0.95)

    print(f"Mean difference (B - A): {effect:.2f}")
    print(f"95% Welch CI: [{interval.low:.2f}, {interval.high:.2f}]")


if __name__ == "__main__":
    main()
