from parser import ISO8583Parser
import json

def main():
    # Parse the message
    # Sample ISO 8583 Message (Hex Dump)
    # MTI: 0200 (Authorization Request)
    # Bitmap: 7224000000000000 
    # Fields Present: 2, 3, 4, 7, 11, 14
    # Note: This is a truncated example for demonstration purposes.
    dummy_hex = "02007224000000000000" 

    print("--- Lightweight ISO 8583 Utils ---")
    print(f"Input Hex: {dummy_hex}\n")

    try:
        parser = ISO8583Parser(dummy_hex)
        result = parser.parse()

        print("Parsing Successful!")
        print(json.dumps(result, indent=4))
        
        print("\n[Info] Active Fields Detected:")
        for field in result['active_fields']:
            print(f" - Field {field}")

    except Exception as e:
        print(f"Error parsing hex: {e}")

if __name__ == "__main__":
    main()
