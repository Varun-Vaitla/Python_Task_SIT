"""
# Function: is_prime(n) - Return True/False
# Test: is_prime(7) -> True, is_prime(10) -> False
"""

def prime(n):
    if n > 1:
        for i in range(2, n):
            if n % i == 0:
                return False
        else:
            return True
    else:
        return False


result = prime(7)
print(result)