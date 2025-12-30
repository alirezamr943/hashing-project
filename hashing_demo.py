import hashlib
import json
import os
from simple_hash import custom_hash_v1, custom_hash_v2, demonstrate_hash_properties


class HashDemonstrator:
    def __init__(self):
        
        self.history_file = "hash_history.json"
        self.hash_history = self.load_history()
    
    def load_history(self):
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r') as f:
                    return json.load(f)
        except:
            pass
        return []
    
    def save_history(self):
        try:
            with open(self.history_file, 'w') as f:
                json.dump(self.hash_history[-10:], f, indent=2)  # Keep last 10
        except:
            pass
    
    def calculate_hashes(self, text):
        results = {
            'input': text,
            'hashes': {
                'Custom Hash V1 (8-char)': custom_hash_v1(text),
                'Custom Hash V2 (for table size 1000)': custom_hash_v2(text, 1000),
                'MD5 (16-char)': hashlib.md5(text.encode()).hexdigest()[:16],
                'SHA-256 (first 16 chars)': hashlib.sha256(text.encode()).hexdigest()[:16],
            }
        }
        
        # Add to history
        self.hash_history.append(results)
        self.save_history()
        
        return results
    
    def verify_integrity(self, original_text, stored_hash, algorithm='custom_v1'):
        if algorithm == 'custom_v1':
            current_hash = custom_hash_v1(original_text)
        elif algorithm == 'md5':
            current_hash = hashlib.md5(original_text.encode()).hexdigest()[:16]
        elif algorithm == 'sha256':
            current_hash = hashlib.sha256(original_text.encode()).hexdigest()[:16]
        else:
            return False
        
        return current_hash == stored_hash, current_hash
    
    def find_similar_hashes(self):
        print("\n" + "="*60)
        print("FINDING SIMILAR HASHES (Collision Demonstration)")
        print("="*60)
        
        if len(self.hash_history) < 2:
            print("Need at least 2 entries in history to compare")
            return
        
        # Check for exact matches (collisions)
        hash_dict = {}
        for entry in self.hash_history:
            hash_val = entry['hashes']['Custom Hash V1 (8-char)']
            if hash_val in hash_dict:
                print(f"\n⚠️  POSSIBLE COLLISION FOUND!")
                print(f"   Input 1: '{hash_dict[hash_val][:30]}...'")
                print(f"   Input 2: '{entry['input'][:30]}...'")
                print(f"   Both produce: {hash_val}")
            else:
                hash_dict[hash_val] = entry['input']
        
        if not any(hash_val in hash_dict for hash_val in hash_dict):
            print("\nNo exact collisions found in history")
            print("(This is expected - collisions are rare with good hash functions)")
    
    def display_menu(self):
        """Display the main menu"""
        print("\n" + "="*60)
        print("HASHING DEMONSTRATION TOOL")
        print("="*60)
        print("1. Calculate hashes for text")
        print("2. Verify data integrity")
        print("3. Show hash properties demonstration")
        print("4. View hash history")
        print("5. Find similar hashes (collision demo)")
        print("6. Clear history")
        print("7. Exit")
        print("="*60)
    
    def run(self):
        while True:
            self.display_menu()
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == '1':
                text = input("Enter text to hash: ").strip()
                if text:
                    results = self.calculate_hashes(text)
                    print("\n" + "-"*40)
                    print(f"Input: '{text}'")
                    print("-"*40)
                    for algo, hash_val in results['hashes'].items():
                        print(f"{algo:30}: {hash_val}")
                    print("-"*40)
            
            elif choice == '2':
                text = input("Enter text to verify: ").strip()
                stored_hash = input("Enter stored hash: ").strip()
                algo = input("Algorithm (custom_v1/md5/sha256): ").strip() or 'custom_v1'
                
                is_valid, current_hash = self.verify_integrity(text, stored_hash, algo)
                print("\n" + "-"*40)
                print("VERIFICATION RESULT:")
                print(f"Input text: '{text}'")
                print(f"Stored hash: {stored_hash}")
                print(f"Current hash: {current_hash}")
                print(f"Status: {'✓ VALID' if is_valid else '✗ TAMPERED'}")
                print("-"*40)
            
            elif choice == '3':
                demonstrate_hash_properties()
            
            elif choice == '4':
                print("\nHASH HISTORY (last 10 entries):")
                print("-"*60)
                for i, entry in enumerate(self.hash_history[-10:], 1):
                    print(f"{i}. Input: '{entry['input'][:30]}...'")
                    print(f"   Hash: {entry['hashes']['Custom Hash V1 (8-char)']}")
                    print("-"*30)
            
            elif choice == '5':
                self.find_similar_hashes()
            elif choice == '6':
                self.hash_history = []
                print("\nHistory cleared!")
            elif choice == '7':
                print("\nThank you for using the Hashing Demonstration Tool!")
                break
            
            else:
                print("\nInvalid choice. Please enter 1-7.")


def main():
    """Main function to run the program"""
    print("="*60)
    print("WELCOME TO SIMPLE HASHING DEMONSTRATION")
    print("="*60)
    print("\nThis tool demonstrates:")
    print("• How hash functions work mathematically")
    print("• Properties of good hash functions")
    print("• Data integrity verification")
    print("• Collision concepts")
    print("\nLet's explore hashing step by step...")
    
    # Create and run demonstrator
    demonstrator = HashDemonstrator()
    demonstrator.run()


if __name__ == "__main__":
    main()