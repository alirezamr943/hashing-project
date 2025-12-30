def custom_hash_v1(text):
    """
    1. تبدیل کاراکتر به عدد
    2. اجرا عملیات ریاضی
    3. ساخت خروجی با تعداد کاراکتر ثابت
    """
    
    hash_value = 0
    
    
    for i, char in enumerate(text):
        char_value = ord(char)
        char_value = char_value * (i + 1)
        hash_value = (hash_value + char_value) % 0xFFFFFFFF  
        hash_value = ((hash_value << 3) | (hash_value >> 29)) & 0xFFFFFFFF
    
    
    return format(hash_value, '08x')


def custom_hash_v2(text, table_size=1000):
   
    hash_val = 0
    prime = 31 
    
    for char in text:
        hash_val = (hash_val * prime + ord(char)) % table_size
    
    return hash_val


def demonstrate_hash_properties():

    print("=" * 60)
    print("DEMONSTRATING HASH FUNCTION PROPERTIES")
    print("=" * 60)
    
    
    print("\n1. DETERMINISTIC PROPERTY:")
    text1 = "Hello World"
    hash1 = custom_hash_v1(text1)
    hash2 = custom_hash_v1(text1)
    print(f"   Input: '{text1}'")
    print(f"   Hash 1: {hash1}")
    print(f"   Hash 2: {hash2}")
    print(f"   Same? {hash1 == hash2}")
    
    
    print("\n2. FIXED SIZE OUTPUT:")
    texts = ["A", "A very long text that goes on and on...", "Hello"]
    for text in texts:
        hash_val = custom_hash_v1(text)
        print(f"   '{text[:20]}...' → {hash_val} (length: {len(hash_val)} chars)")
    
    
    print("\n3. AVALANCHE EFFECT (Small input change → Big output change):")
    text1 = "Hello World"
    text2 = "Hello World!"
    text3 = "hello World" 
    
    hash1 = custom_hash_v1(text1)
    hash2 = custom_hash_v1(text2)
    hash3 = custom_hash_v1(text3)
    
    print(f"   Input 1: '{text1}' → {hash1}")
    print(f"   Input 2: '{text2}' → {hash2}")
    print(f"   Input 3: '{text3}' → {hash3}")
    print(f"   Changed 1 character → {100 - (sum(a==b for a,b in zip(hash1, hash3))/8*100):.1f}% different hash")
    
    
    print("\n4. COLLISION CONCEPT:")
    print("   Different inputs MIGHT produce same output (collision)")
    print("   With our 8-char hex hash, there are 16^8 ≈ 4.3 billion possibilities")
    print("   Birthday Paradox: With ~77,000 inputs, 50% chance of collision")


if __name__ == "__main__":
    
    demonstrate_hash_properties()