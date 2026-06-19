import requests

def get_realtime_exchange_rate():
    # Free API endpoint that does not require an API key
    url = "https://open.er-api.com/v6/latest/USD"
    
    try:
        response = requests.get(url)
        # Check if the HTTP request was successful (status code 200)
        response.raise_for_status() 
        
        data = response.json()
        # Extract the 'KRW' value from the 'rates' dictionary
        return data['rates']['KRW']
        
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Failed to fetch exchange rate data: {e}")
        print("Falling back to the default fixed rate (1,380 KRW).")
        return 1380.0

def get_valid_amount(prompt_message):
    while True:
        try:
            # Try to convert the user input into a float
            amount = float(input(prompt_message))
            
            # Check if the entered amount is positive
            if amount <= 0:
                print("❌ Please enter an amount greater than 0.")
                continue # Restart the loop
                
            return amount # Return the valid amount and exit the loop
            
        except ValueError:
            # Handles cases where the user inputs non-numeric characters
            print("❌ Invalid input. Please enter numbers only! (e.g., 1000, 10.5)")

def realtime_converter():
    print("🔄 Fetching real-time exchange rates...")
    usd_to_krw_rate = get_realtime_exchange_rate()
    print(f"📈 Current Exchange Rate: 1 USD = {usd_to_krw_rate:,.2f} KRW\n")
    
    while True:
        print("=== Real-time Currency Converter ===")
        print("1. USD -> KRW (Dollars to Won)")
        print("2. KRW -> USD (Won to Dollars)")
        print("3. Exit")
        
        choice = input("Select an option (1/2/3): ")
        
        if choice == '1':
            # Integrates the validation helper function we tested
            usd = get_valid_amount("Enter the amount in USD: ")
            krw = usd * usd_to_krw_rate
            print(f"💵 {usd:,.2f} USD = ₩ {krw:,.0f} KRW\n")
        elif choice == '2':
            # Integrates the validation helper function we tested
            krw = get_valid_amount("Enter the amount in KRW: ")
            usd = krw / usd_to_krw_rate
            print(f"₩ {krw:,.0f} KRW = 💵 {usd:,.2f} USD\n")
        elif choice == '3':
            print("👋 Thank you for using the Currency Converter. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.\n")

if __name__ == "__main__":
    realtime_converter()
    