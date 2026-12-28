def f1_micro(y_true: list[int], y_pred: list[int]) -> float:
    """
    Returns the micro-averaged F1 score as a Python float. Rounding to four decimals is optional.
    """
    # Write code here
    n = len(y_true)
    s = 0
    for index, val in enumerate(y_true):
        if val == y_pred[index]:
            s += 1
    return round(s/n, 4)