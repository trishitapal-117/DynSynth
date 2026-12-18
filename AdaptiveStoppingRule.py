class PlanningStopRule:
    def __init__(self, epsilon=0.05, k=3, alpha=0.25):
        """
        epsilon: minimum relative width improvement, e.g. 0.05 means 5%
        k: stop after this many consecutive low-improvement trees
        alpha: maximum planning time as a fraction of estimated execution time
        """
        self.epsilon = epsilon
        self.k = k
        self.alpha = alpha

        self.previous_width = None
        self.low_improvement_count = 0

    def should_stop(
        self,
        current_width,
        planning_seconds,
        estimated_execution_seconds=None
    ):
        """
        Check whether planning should stop.

        Returns:
            (stop, reason)
        """
        current_width = max(1, current_width)

        # Compare this tree's width with the previous tree's width.
        if self.previous_width is not None:
            improvement = (
                self.previous_width - current_width
            ) / max(1, self.previous_width)

            if improvement < self.epsilon:
                self.low_improvement_count += 1
            else:
                self.low_improvement_count = 0

        self.previous_width = current_width

        # Stop if improvement has been small for k consecutive trees.
        if self.low_improvement_count >= self.k:
            return True, "Tree width improvement stayed below the threshold"

        # Stop if planning has taken too long compared with estimated execution.
        if estimated_execution_seconds is not None:
            if estimated_execution_seconds > 0:
                time_limit = self.alpha * estimated_execution_seconds

                if planning_seconds >= time_limit:
                    return True, "Planning-time limit reached"

        return False, "Continue planning"


if __name__ == "__main__":
    # This is a small test of the stopping rule, not the DPSynth solver.
    stop_rule = PlanningStopRule(
        epsilon=0.05,
        k=3,
        alpha=0.25
    )

    sample_widths = [20, 19, 19, 19, 19]

    for planning_seconds, width in enumerate(sample_widths, start=1):
        stop, reason = stop_rule.should_stop(
            current_width=width,
            planning_seconds=planning_seconds
        )

        print(
            f"Planning time: {planning_seconds}s, "
            f"tree width: {width} — {reason}"
        )

        if stop:
            print("The stopping rule decided to stop planning.")
            break


