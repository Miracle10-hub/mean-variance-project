import numpy as np

def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    array = np.array(numbers).reshape(3, 3)

    calculations = {
        'mean': [
            [float(x) for x in np.mean(array, axis=0)],
            [float(x) for x in np.mean(array, axis=1)],
            float(np.mean(array))
        ],
        'variance': [
            [float(x) for x in np.var(array, axis=0)],
            [float(x) for x in np.var(array, axis=1)],
            float(np.var(array))
        ],
        'standard deviation': [
            [float(x) for x in np.std(array, axis=0)],
            [float(x) for x in np.std(array, axis=1)],
            float(np.std(array))
        ],
        'max': [
            [int(x) for x in np.max(array, axis=0)],
            [int(x) for x in np.max(array, axis=1)],
            int(np.max(array))
        ],
        'min': [
            [int(x) for x in np.min(array, axis=0)],
            [int(x) for x in np.min(array, axis=1)],
            int(np.min(array))
        ],
        'sum': [
            [int(x) for x in np.sum(array, axis=0)],
            [int(x) for x in np.sum(array, axis=1)],
            int(np.sum(array))
        ]
    }

    return calculations