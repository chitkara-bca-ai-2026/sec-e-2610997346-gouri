import os

def initialize_report(filename):
    if not os.path.exists(filename):
        sample_text = (
            "Annual Technology and AI Progress Report.\n"
            "The adoption of Artificial Intelligence accelerated across business units.\n"
            "AI algorithms improved diagnostic accuracy in healthcare operations.\n"
            "Data engineering pipelines were upgraded to support real-time data streaming.\n"
            "The company plans further investments in AI research and machine learning."
        )
        with open(filename, "w", encoding="utf-8") as file:
            file.write(sample_text)

def search_keyword(filename, keyword):
    print(f"--- Search Results for '{keyword}' ---")
    total_occurrences = 0
    keyword_lower = keyword.lower()
    
    with open(filename, "r", encoding="utf-8") as file:
        for line_num, line in enumerate(file, start=1):
            line_clean = line.rstrip()
            line_lower = line_clean.lower()
            
            if keyword_lower in line_lower:
                count = line_lower.count(keyword_lower)
                total_occurrences += count
                match_label = "match" if count == 1 else "matches"
                print(f"Line {line_num} ({count} {match_label}): {line_clean}")
                
    if total_occurrences > 0:
        print(f"\n[FOUND] Total occurrences of '{keyword}': {total_occurrences}")
    else:
        print(f"\n[NOT FOUND] No occurrences of '{keyword}' found.")

def display_document(filename):
    print(f"--- Full Report Document ({filename}) ---")
    with open(filename, "r", encoding="utf-8") as file:
        for line_num, line in enumerate(file, start=1):
            print(f"{line_num} | {line.rstrip()}")

def main():
    filename = "report.txt"
    initialize_report(filename)
    
    print("-" * 35)
    print("      KEYWORD SEARCH UTILITY")
    print("-" * 35)
    
    while True:
        print("\nSelect an operation:")
        print("1. Search Keyword in Document")
        print("2. View Full Document")
        print("3. Exit")
        
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == "1":
            if os.path.exists(filename):
                keyword = input("Enter keyword to search: ").strip()
                search_keyword(filename, keyword)
            else:
                print(f"Error: '{filename}' not found.")
                
        elif choice == "2":
            if os.path.exists(filename):
                display_document(filename)
            else:
                print(f"Error: '{filename}' not found.")
                
        elif choice == "3":
            print("Thank you for using Keyword Search Utility. Goodbye!")
            break
            
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
