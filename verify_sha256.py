import hashlib
from sha256 import SHA256
import sys

def verify():
    test_cases = [
        "",
        "abc",
        "hello world",
        "The quick brown fox jumps over the lazy dog",
        "The quick brown fox jumps over the lazy dog.",
        "a" * 1000
    ]
    
    print("Verifying SHA256 Implementation...")
    print("-" * 60)
    
    all_passed = True
    
    for msg in test_cases:
        # Expected
        expected = hashlib.sha256(msg.encode('utf-8')).hexdigest()
        
        # Actual
        hasher = SHA256(msg)
        actual = hasher.digest()
        
        if expected == actual:
            print(f"[PASS] Input: '{msg[:30]}...'")
        else:
            print(f"[FAIL] Input: '{msg[:30]}...'")
            print(f"  Expected: {expected}")
            print(f"  Actual:   {actual}")
            all_passed = False
            
    print("-" * 60)
    if all_passed:
        print("All tests passed successfully!")
        sys.exit(0)
    else:
        print("Some tests failed.")
        sys.exit(1)

if __name__ == "__main__":
    verify()
