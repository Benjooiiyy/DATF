from math import isfinite, sqrt


def summarize_measurements(
    readings: list[float],
    background: float = 0.0,
    scale: float = 1.0,
    max_abs_value: float | None = None,
) -> tuple[float, float, int]:
    """
    Summarize a list of measurements. by calculating the mean, standard deviation, after correcting for bacckground and scaling, will also remove any infinte values or empty values and the removed values from the corrctions

    Args:
        readings: A list of measurement values.
        background: The background level to subtract from each reading.
        scale: The scale factor to apply to each reading.
        max_abs_value: The maximum absolute value allowed for each reading.

    Returns:
        A tuple containing the mean, standard deviation, and count of valid measurements.

     Example:
        >>> mean, std, n = summarize_measurements(
        ...     [10.0, 12.0, 14.0, float("nan"), 100.0],
        ...     background=2.0,
        ...     scale=0.5,
        ...     max_abs_value=10.0,
        ... )
        >>> print(mean, round(std, 3), n)
        5.0 0.816 3
    """
    if not readings:
        raise ValueError("No measurements provided")

    if not isfinite(scale) or scale <= 0:
        raise ValueError("Scale must be positive and finite")

    if not isfinite(background):
        raise ValueError("Background must be finite")

    if max_abs_value is not None and max_abs_value < 0:
        raise ValueError("Maximum value cannot be negative")

    processed = []

    for reading in readings:
        if not isfinite(reading):
            continue

        value = (reading - background) * scale

        if max_abs_value is not None and abs(value) > max_abs_value:
            continue

        processed.append(value)

    if not processed:
        raise ValueError("No valid measurements remaining")

    mean = sum(processed) / len(processed)

    variance = sum((value - mean) ** 2 for value in processed) / len(processed)

    return mean, sqrt(variance), len(processed)


def detect_signal_events(
    signal: list[float],
    threshold: float,
    min_hits: int = 2,
    max_gap: int = 0,
) -> list[tuple[int, int, float]]:
    """Find events in a signal where it rises above a threshold.

    An event is a stretch of the signal in which samples are strictly above
    ``threshold``. Short dips below the threshold of up to ``max_gap`` samples
    do not end an event, so one noisy pulse is not split into several.
    
    Args:
        signal: Signal values sampled at equally spaced points, in any unit.
            The index of a value is its sample number (time step).
        threshold: Level a sample must strictly exceed to count as a hit, in
            the same units as ``signal``. A sample equal to the threshold is
            not a hit, and NaN values are never hits.
        min_hits: Minimum number of samples above ``threshold`` that an event
            must contain to be kept. Samples inside gaps are not counted. Must
            be at least 1. Defaults to 2.
        max_gap: Maximum number of consecutive samples at or below
            ``threshold`` allowed inside a single event. Must not be negative.
            Defaults to 0, meaning any dip ends the event.
            
    Returns:
        A list of events in the order they occur, each given as a tuple
        ``(start, stop, peak)``. ``start`` is the index of the first sample
        above the threshold, ``stop`` is the index just after the last sample
        above the threshold (so ``signal[start:stop]`` is the event, as with
        Python slices), and ``peak`` is the largest value in the event. The
        list is empty if no events are found, including for an empty signal.
    Raises:
        ValueError: If ``min_hits`` is less than 1 or ``max_gap`` is negative.

    Example:
        >>> signal = [0.1, 0.2, 3.0, 5.0, 0.3, 4.0, 0.2, 0.1, 6.0, 0.0]
        >>> detect_signal_events(signal, threshold=1.0)
        [(2, 4, 5.0)]
        >>> detect_signal_events(signal, threshold=1.0, max_gap=1)
        [(2, 6, 5.0)]
        >>> detect_signal_events(signal, threshold=1.0, min_hits=1)
        [(2, 4, 5.0), (5, 6, 4.0), (8, 9, 6.0)]
        """
    if min_hits < 1:
        raise ValueError("min_hits must be positive")

    if max_gap < 0:
        raise ValueError("max_gap cannot be negative")

    events = []
    start = None
    last_hit = -1
    hits = 0
    peak = float("-inf")

    for i in range(len(signal)):

        if signal[i] > threshold:

            if start is None:
                start = i
                hits = 0
                peak = signal[i]

            hits += 1
            peak = max(peak, signal[i])
            last_hit = i

        elif start is not None and i - last_hit > max_gap:

                if hits >= min_hits:
                    events.append((start, last_hit + 1, peak))

                start = None
                hits = 0
                peak = float("-inf")

    if start is not None and hits >= min_hits:
        events.append((start, last_hit + 1, peak))

    return events
