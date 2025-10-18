import secrets


class ShiftProcessor:
    """Handles random bit-shifting operations on numbers."""
    
    def __init__(self, max_value=5000, max_shift=5):
        """
        Initialize the ShiftProcessor.
        
        Args:
            max_value: Maximum value for random number generation
            max_shift: Maximum number of bits to shift
        """
        self.max_value = max_value
        self.max_shift = max_shift
        self.last_direction = None
        self.history = []
    
    def apply_shift(self, value):
        """
        Apply a random bit shift to a value.
        
        Args:
            value: The number to shift
            
        Returns:
            The shifted value
        """
        direction = secrets.choice([1, 2])  # 1=left, 2=right
        shift_amount = secrets.randbelow(self.max_shift)
        self.last_direction = direction
        
        if direction == 1:
            value = value << shift_amount
        else:
            value = value >> shift_amount
        
        self.history.append({
            'direction': 'left' if direction == 1 else 'right',
            'amount': shift_amount,
            'result': value
        })
        
        return value
    
    def process(self, num=None, iterations=30, verbose=False):
        """
        Process a number through multiple random shifts.
        
        Args:
            num: Starting number (generates random if None)
            iterations: Number of shifts to apply
            verbose: Whether to print each step
            
        Returns:
            tuple: (original_number, final_result, history)
        """
        if num is None:
            num = secrets.randbelow(self.max_value)
        
        self.history = []
        result = num
        
        if verbose:
            print(f"Original number: {num}")
        
        for _ in range(iterations):
            result = self.apply_shift(result)
            if verbose:
                print(self.last_direction)
        
        return num, result, self.history
