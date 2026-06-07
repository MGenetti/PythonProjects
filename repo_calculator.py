# this is a repo calculator
# it calculates the haircut, levered yield, and borrowed amount for securitized repo transactions

def main():
    while True:
        print("\n" + "=" * 50)
        print("REPO Calculator")
        print("=" * 50)

        # determine which calculation the user wants to perform
        print("Which calculation would you like to perform?")
        print("1. Calculate Haircut")
        print("2. Calculate Levered Yield")
        print("3. Calculate Borrowed Amount")
        print("4. Exit")

        choice = input("Enter the number corresponding to your choice: ")

        if choice == "1":
            calculate_haircut()
        elif choice == "2":
            calculate_levered_yield()
        elif choice == "3":
            calculate_borrowed_amount()
        elif choice == "4":
            print("Exiting the calculator.")
            break # script stops here
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

def get_common_inputs():
    original_face = float(input("Original Face Value: "))
    factor = float(input("Factor (use 1.0 if not applicable): "))
    market_price = float(input("Current Market Price: "))
    sofr_rate = float(input("Current SOFR Rate (%): "))
    repo_spread = float(input("Current Repo Spread (bps): "))
    return original_face, factor, market_price, sofr_rate, repo_spread

def derive_market_values(original_face, factor, market_price, sofr_rate, repo_spread):
    current_face = original_face * factor
    market_value = current_face * (market_price / 100)
    repo_rate = sofr_rate + (repo_spread / 100) # repo spread bps -> %
    return current_face, market_value, repo_rate

def calculate_haircut():
    print("--- Calculate Haircut ---")
    original_face, factor, market_price, sofr_rate, repo_spread = get_common_inputs()
    borrowed_amount = float(input("Borrowed Amount ($): "))

    current_face, market_value, repo_rate = derive_market_values(original_face, factor,
        market_price, sofr_rate, repo_spread                                                         
    )

    if market_value == 0:
        print("Market value cannot be zero. Please check your inputs.")
        return
    
    haircut = 1 - (borrowed_amount / market_value)
    print(f"Calculated Haircut: {haircut:.2%}")
    print(f"Reverse Repo Haircut: {1-haircut:.2%}")

def calculate_borrowed_amount():
    print("--- Calculate Borrowed Amount ---")
    original_face, factor, market_price, sofr_rate, repo_spread = get_common_inputs()
    haircut = float(input("Haircut %: ")) / 100 # convert percentage to decimal

    current_face, market_value, repo_rate = derive_market_values(original_face, factor,
        market_price, sofr_rate, repo_spread 
    )

    borrowed_amount = market_value * (1 - haircut)
    print(f"Calculated Market Value: ${market_value:,.2f}")
    print(f"Calculated Borrowed Amount: ${borrowed_amount:,.2f}")

def calculate_levered_yield():
    print("--- Calculate Levered Yield ---")
    original_face, factor, market_price, sofr_rate, repo_spread = get_common_inputs()
    asset_yield = float(input("Asset Yield (%): "))
    haircut = float(input("Haircut %: ")) / 100 # convert percentage to decimal

    current_face, market_value, repo_rate = derive_market_values(original_face, factor,
        market_price, sofr_rate, repo_spread 
    )

    borrowed_amount = market_value * (1 - haircut)
    equity = market_value - borrowed_amount #amount of money dealer holds

    gross_income = (asset_yield / 100) * market_value
    financing_cost = (repo_rate / 100) * borrowed_amount
    net_income = gross_income - financing_cost

    if equity == 0:
        print("Error, equity cannot be zero. Please check your inputs.")
        return
        
    levered_yield = (net_income / equity) 
        
    print(f"Calculated Levered Yield: {levered_yield:.2%}")

if __name__ == "__main__":
    main()





