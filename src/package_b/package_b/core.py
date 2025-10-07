"""
Core functionality for package B
"""

import numpy as np
import pandas as pd
from scipy import stats


def process_data(data):
    """
    Process numerical data using scipy and pandas
    
    Args:
        data: Input data (list or array)
        
    Returns:
        dict: Processed statistics
    """
    arr = np.array(data)
    df = pd.DataFrame({'values': arr})
    
    result = {
        'mean': np.mean(arr),
        'std': np.std(arr),
        'median': np.median(arr),
        'skewness': stats.skew(arr),
        'kurtosis': stats.kurtosis(arr),
        'dataframe_shape': df.shape
    }
    
    return result