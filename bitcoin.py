"""
    In this project, you'll create a program that that tells
    you when the value of your Bitcoin falls below $30,000.

    You will need to:
    - Create a function to convert Bitcoin to USD
    - If your Bitcoin falls below $30,000, print a message.

    You can assume that 1 Bitcoin is worth $40,000

"""


investment_in_bitcoin = 1.2
bitcoin_to_usd = 40000

# 1) Define the function to calculate Bitcoin to USD
def bitcoinToUSD(bitcoin_amount, bitcoin_value_usd):
    # Calculate the value of Bitcoin in USD
    bitcoin_value = bitcoin_amount * bitcoin_value_usd
    return bitcoin_value

# 2) Use the function to calculate the value of your Bitcoin in USD
bitcoin_value_in_usd = bitcoinToUSD(investment_in_bitcoin, bitcoin_to_usd)

# Check if the value is below $30,000 and print a message if true
if bitcoin_value_in_usd < 30000:
    print("Alert: The value of your Bitcoin investment has fallen below $30,000!")
else:
    # Use .format() instead of f-strings for compatibility with Python 2
    print("Your Bitcoin investment is worth ${:.2f}.".format(bitcoin_value_in_usd))
