import json
import toon
import tiktoken
from typing import List, Dict, Any


def compare_toon_json_tokens():
    """
    Encodes a sample dataset to JSON and TOON, then compares token counts.
    Provides formatted output for report attachment.
    """
    print(" Starting Token Comparison...\n")
    data: Dict[str, List[Dict[str, Any]]] = {
        "users": [
            {"id": 1, "name": "Alice", "role": "admin"},
            {"id": 2, "name": "Bob", "role": "user"},
            {"id": 3, "name": "Charlie", "role": "editor"},
        ],
    }

    jsonData: str = json.dumps(data, indent=2)
    toonData: str = toon.encode(data)
    tokenizer = tiktoken.encoding_for_model("gpt-4o-mini")
    jsonTokens: int = len(tokenizer.encode(jsonData))
    toonTokens: int = len(tokenizer.encode(toonData))
    print("\n\n--- 1.Token Comparison ---\n")
    print(f"JSON Tokens : {jsonTokens}")
    print(f"TOON Tokens : {toonTokens}")

    if jsonTokens > 0:
        savings = ((jsonTokens - toonTokens) / jsonTokens) * 100
        print(f"Savings     : {savings:.2f}%")
    else:
        print("Savings     : N/A (JSON token count is zero)")

    print("\nToken Comparison Complete.")


def basic_toon_usage():
    """
    Demonstrates simple TOON encoding and decoding (round-trip check).
    """
    print("\n\n--- 2.Basic TOON Encode/Decode Test ---\n")


    data: List[Dict[str, Any]] = [
        {"name": "Alice", "age": 30, "city": "New York"},
        {"name": "Bob", "age": 24, "city": "London"},
        {"name": "Charlie", "age": 35, "city": "Paris"},
    ]

    toon_string: str = toon.encode(data)
    print("TOON Encoded String:")
    print("--------------------")
    print(toon_string, "\n")
    data_decoded: List[Dict[str, Any]] = toon.decode(toon_string)
    print("Decoded Python Object:")
    print("-----------------------")
    print(data_decoded, "\n")
    is_match: bool = data == data_decoded
    print(f"Original data matches decoded data: {is_match}")
    print("\nBasic TOON Encode/Decode Test Complete.\n")


if __name__ == "__main__":
    compare_toon_json_tokens()
    print( "=" * 100 )
    basic_toon_usage()


#pip install toon-python 
